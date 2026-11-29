//+------------------------------------------------------------------+
//| GoldVolumeBreakout_v1 — Coulling VPA + Brooks retest              |
//| Tick-volume dinormalisasi per jam (20 hari). Bias M30, trade M15. |
//| Entry via pending stop setelah breakout + retest volume rendah.   |
//+------------------------------------------------------------------+
#property strict
#include <Trade/Trade.mqh>
CTrade trade;

input double  InpLot            = 0.01;
input int     InpBoxBars        = 16;       // ~4 jam di M15
input double  InpBoxATRMax      = 2.5;      // range box <= 2.5 ATR
input double  InpBoxVRMax       = 0.9;      // volume saat konsolidasi rendah
input double  InpBreakATR       = 0.2;      // close di atas box + 0.2 ATR
input double  InpRangeATRMin    = 1.3;      // wide spread candle
input double  InpBodyMin        = 0.60;     // body >= 60% range
input double  InpCloseTop       = 0.75;     // close di 25% teratas
input double  InpBreakVRMin     = 1.8;      // volume breakout
input double  InpRetestVRMax    = 1.5;      // volume retest rendah
input double  InpRetestZoneATR  = 0.50;     // zona retest box +- 0.5 ATR
input double  InpCancelATR      = 1.00;     // batal jika close > 1 ATR dari box
input bool    InpUseRetest      = true;     // false = entry market di breakout
input int     InpRetestBars     = 5;        // maks 5 bar
input int     InpSLATRMax       = 15;       // skip jika SL > 1.5 ATR (x10)
input double  InpSLATR          = 0.50;     // SL di bawah box - 0.5 ATR
input double  InpTimeStopBars   = 8;
input double  InpMaxSpreadPct   = 0.10;     // spread <= 10% SL distance
input double  InpMaxSpreadPts   = 50;
input int     InpMaxTradesDay   = 3;
input int     InpStartHour      = 7;
input int     InpEndHour        = 20;
input ulong   InpMagic          = 20261202;

int atrH=INVALID_HANDLE;
datetime lastBar=0,setupTime=0,entryTime=0;
int tradesToday=0,currentDay=-1;
bool setupActive=false,bullSetup=false;
double boxHi=0,boxLo=0,boxH=0,atrNow=0;
double riskMoney=0; bool partialDone=false; int posDir=0;

double ATRVal(int s){double b[1];return (atrH!=INVALID_HANDLE&&CopyBuffer(atrH,0,s,1,b)>0)?b[0]:0.0;}
double TickVol(int s){long v[];if(CopyTickVolume(_Symbol,_Period,s,1,v)<1)return 0.0;return (double)v[0];}
double MedianVR(int s){
   int per=(int)PeriodSeconds(_Period); if(per<=0) return 0;
   int perDay=86400/per; if(perDay<=0) return 0;
   MqlDateTime t; TimeToStruct(iTime(_Symbol,_Period,s),t);
   int slot=(t.hour*3600+t.min*60)/per;
   double a[]; ArrayResize(a,20); int n=0;
   for(int d=1;d<=20;d++){
      int sh=d*perDay+slot;
      double v=TickVol(sh); if(v>0) a[n++]=v;
   }
   if(n<10) return 0;
   ArrayResize(a,n); ArraySort(a);
   if(n%2==1) return a[n/2];
   return (a[n/2-1]+a[n/2])/2.0;
}
double VR(int s){double m=MedianVR(s);return (m>0)?TickVol(s)/m:0.0;}
double EMA(int p,int s){
   int c=p+30;double a[];ArraySetAsSeries(a,true);
   if(CopyClose(_Symbol,_Period,s,c,a)<p)return 0;
   double k=2.0/(p+1),e=0;for(int i=c-1;i>=0;i--)e+=a[i];e/=c;
   for(int i=c-2;i>=0;i--)e=a[i]*k+e*(1-k);return e;}
int CountToday(){int c=0;datetime t0=StringToTime(TimeToString(TimeCurrent(),TIME_DATE));
   for(int i=HistoryDealsTotal()-1;i>=0;i--){ulong t=HistoryDealGetTicket(i);if(!t)continue;
      if((ulong)HistoryDealGetInteger(t,DEAL_MAGIC)!=InpMagic)continue;
      if(HistoryDealGetInteger(t,DEAL_TIME)<t0)break;
      if(HistoryDealGetInteger(t,DEAL_ENTRY)==DEAL_ENTRY_IN)c++;}return c;}
bool HasPending(){for(int i=OrdersTotal()-1;i>=0;i--){ulong t=OrderGetTicket(i);
   if(t&&(ulong)OrderGetInteger(ORDER_MAGIC)==InpMagic)return true;}return false;}
bool HasPos(){for(int i=PositionsTotal()-1;i>=0;i--){ulong t=PositionGetTicket(i);
   if(t&&PositionSelectByTicket(t)&&(ulong)PositionGetInteger(POSITION_MAGIC)==InpMagic&&PositionGetString(POSITION_SYMBOL)==_Symbol)return true;}return false;}

void Manage(){
   double bid=SymbolInfoDouble(_Symbol,SYMBOL_BID),ask=SymbolInfoDouble(_Symbol,SYMBOL_ASK);
   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
   double atr=ATRVal(1);
   for(int i=PositionsTotal()-1;i>=0;i--){
      ulong t=PositionGetTicket(i); if(!t||!PositionSelectByTicket(t))continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC)!=InpMagic||PositionGetString(POSITION_SYMBOL)!=_Symbol)continue;
      double pr=PositionGetDouble(POSITION_PROFIT),sl=PositionGetDouble(POSITION_SL),tp=PositionGetDouble(POSITION_TP);
      double vol=PositionGetDouble(POSITION_VOLUME),op=PositionGetDouble(POSITION_PRICE_OPEN);
      long ty=PositionGetInteger(POSITION_TYPE);
      double dist=MathAbs(op-sl);
      if(!partialDone&&dist>0&&riskMoney>0&&pr>=riskMoney&&vol>InpLot*0.5){
         trade.PositionClosePartial(t,vol/2.0);
         partialDone=true;
         double be=NormalizeDouble(op+(ty==POSITION_TYPE_BUY?10*pt:-10*pt),_Digits);
         trade.PositionModify(t,be,tp);
      }
      int bars=(int)((TimeCurrent()-entryTime)/PeriodSeconds(_Period));
      if(bars>InpTimeStopBars&&riskMoney>0&&pr<0.5*riskMoney){trade.PositionClose(t);continue;}
      if(partialDone&&atr>0){
         if(ty==POSITION_TYPE_BUY){double ns=MathMax(sl,bid-atr*InpSLATR);
            if(ns>sl+pt&&ns<bid-pt)trade.PositionModify(t,NormalizeDouble(ns,_Digits),tp);}
         else{double ns=(sl==0)?ask+atr*InpSLATR:MathMin(sl,ask+atr*InpSLATR);
            if((ns<sl||sl==0)&&ns>ask+pt)trade.PositionModify(t,NormalizeDouble(ns,_Digits),tp);}
      }
   }
}

int OnInit(){atrH=iATR(_Symbol,_Period,14);if(atrH==INVALID_HANDLE)return INIT_FAILED;
   trade.SetExpertMagicNumber(InpMagic);trade.SetDeviationInPoints(30);trade.SetTypeFillingBySymbol(_Symbol);return INIT_SUCCEEDED;}
void OnDeinit(const int r){if(atrH!=INVALID_HANDLE)IndicatorRelease(atrH);}

void OnTick(){
   Manage();
   datetime t1=iTime(_Symbol,_Period,1);
   if(t1==lastBar)return;
   lastBar=t1;
   MqlDateTime st;TimeToStruct(TimeCurrent(),st);int day=st.day;
   if(day!=currentDay){currentDay=day;tradesToday=CountToday();setupActive=false;}
   if(st.hour<InpStartHour||st.hour>=InpEndHour)return;
   if(tradesToday>=InpMaxTradesDay||HasPos()||HasPending())return;

   double atr=ATRVal(1); if(atr<=0)return;
   atrNow=atr;
   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
   double spr=(double)SymbolInfoInteger(_Symbol,SYMBOL_SPREAD)*pt;
   long stops=SymbolInfoInteger(_Symbol,SYMBOL_TRADE_STOPS_LEVEL);
   double minD=MathMax((double)stops+2.0,30.0)*pt;

   // Bias M30: EMA50 naik (proxy: EMA50 sekarang > 3 bar lalu, di chart TF)
   double e50=EMA(50,1),e50p=EMA(50,4);
   if(e50==0||e50p==0)return;
   bool biasBull=(iClose(_Symbol,_Period,1)>e50&&e50>e50p);
   bool biasBear=(iClose(_Symbol,_Period,1)<e50&&e50<e50p);
   if(!biasBull&&!biasBear)return;

   if(!setupActive){
      // Box dari 16 bar sebelum bar breakout (shift 2..17)
      double hi=-DBL_MAX,lo=DBL_MAX,vsum=0;int cnt=0;
      for(int s=2;s<=InpBoxBars+1;s++){
         hi=MathMax(hi,iHigh(_Symbol,_Period,s));
         lo=MathMin(lo,iLow(_Symbol,_Period,s));
         double v=VR(s); if(v>0){vsum+=v;cnt++;}
      }
      if(cnt<5||hi<=lo)return;
      double width=hi-lo;
      if(width>InpBoxATRMax*atr)return;
      if(vsum/cnt>InpBoxVRMax)return;

      double o1=iOpen(_Symbol,_Period,1),c1=iClose(_Symbol,_Period,1),h1=iHigh(_Symbol,_Period,1),l1=iLow(_Symbol,_Period,1);
      double rng=h1-l1; if(rng<=0)return;
      double body=MathAbs(c1-o1);
      bool wide=(rng>=InpRangeATRMin*atr&&body>=InpBodyMin*rng);
      bool breakBull=(biasBull&&c1>hi+InpBreakATR*atr&&c1>=l1+InpCloseTop*rng&&wide&&VR(1)>=InpBreakVRMin);
      bool breakBear=(biasBear&&c1<lo-InpBreakATR*atr&&c1<=h1-InpCloseTop*rng&&wide&&VR(1)>=InpBreakVRMin);
      if(!breakBull&&!breakBear)return;
      if(!InpUseRetest){
         double entry=NormalizeDouble(c1,_Digits);
         double risk=atr;
         double sl,tp2;
         if(breakBull){sl=NormalizeDouble(entry-risk,_Digits);tp2=NormalizeDouble(entry+2*risk,_Digits);}
         else{sl=NormalizeDouble(entry+risk,_Digits);tp2=NormalizeDouble(entry-2*risk,_Digits);}
         if(spr>risk*InpMaxSpreadPct)return;
         bool ok=breakBull?trade.Buy(InpLot,_Symbol,0.0,sl,tp2):trade.Sell(InpLot,_Symbol,0.0,sl,tp2);
         if(ok&&trade.ResultRetcode()==TRADE_RETCODE_DONE){
            double tv=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_VALUE);
            double ts=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_SIZE);
            riskMoney=(ts>0)?(risk/ts)*tv*InpLot:risk*InpLot*100.0;
            partialDone=false;entryTime=TimeCurrent();tradesToday++;
            Print("VOL_MARKET_ENTRY ",_Symbol," bull=",breakBull," risk$=",DoubleToString(riskMoney,2));}
         return;
      }
      setupActive=true;bullSetup=breakBull;boxHi=hi;boxLo=lo;boxH=width;setupTime=t1;
      Print("VOL_SETUP ",_Symbol," bull=",bullSetup," box=",DoubleToString(boxHi,2),"/",DoubleToString(boxLo,2)," VR=",DoubleToString(VR(1),2));
      return;
   }

   int bars=(int)((t1-setupTime)/PeriodSeconds(_Period));
   if(bars>InpRetestBars){setupActive=false;return;}
   if(t1==setupTime)return;

   double c=iClose(_Symbol,_Period,1),l=iLow(_Symbol,_Period,1),h=iHigh(_Symbol,_Period,1);
   double zone=InpRetestZoneATR*atr;
   bool retestOK=false;
   if(bullSetup){
      retestOK=(l<=boxHi+zone&&l>=boxHi-zone&&VR(1)<=InpRetestVRMax&&c>boxHi-InpRetestZoneATR*atr);
      // false breakout: close jauh di bawah box
      if(c<boxHi-InpCancelATR*atr){setupActive=false;return;}
   }else{
      retestOK=(h>=boxLo-zone&&h<=boxLo+zone&&VR(1)<=InpRetestVRMax&&c<boxLo+InpRetestZoneATR*atr);
      if(c>boxLo+InpCancelATR*atr){setupActive=false;return;}
   }
   Print("VOL_RETEST ",TimeToString(iTime(_Symbol,_Period,1))," bull=",bullSetup," ok=",retestOK," VR=",DoubleToString(VR(1),2)," c=",DoubleToString(c,5)," box=",DoubleToString(boxHi,5),"/",DoubleToString(boxLo,5));
   if(!retestOK)return;
   // Konfirmasi TF lebih cepat: EMA20 pada M5 via CopyClose M5
   double m5[];ArraySetAsSeries(m5,true);
   if(CopyClose(_Symbol,PERIOD_M5,1,25,m5)<20)return;
   double e20m5=0;for(int i=0;i<20;i++)e20m5+=m5[i];e20m5/=20;
   Print("VOL_M5 ",DoubleToString(m5[0],5)," SMA20=",DoubleToString(e20m5,5)," bull=",bullSetup);
   if(bullSetup&&m5[0]<=e20m5)return;
   if(!bullSetup&&m5[0]>=e20m5)return;

   double entry,sl,tp1,tp2,risk;
   if(bullSetup){
      entry=NormalizeDouble(h+pt,_Digits);
      sl=NormalizeDouble(MathMin(l,boxHi-InpSLATR*atr)-pt,_Digits);
      risk=entry-sl;
      tp1=NormalizeDouble(entry+risk,_Digits);
      tp2=NormalizeDouble(MathMin(entry+3*risk,entry+boxH),_Digits);
   }else{
      entry=NormalizeDouble(l-pt,_Digits);
      sl=NormalizeDouble(MathMax(h,boxLo+InpSLATR*atr)+pt,_Digits);
      risk=sl-entry;
      tp1=NormalizeDouble(entry-risk,_Digits);
      tp2=NormalizeDouble(MathMax(entry-3*risk,entry-boxH),_Digits);
   }
   Print("VOL_GUARD risk=",DoubleToString(risk,5)," max=",DoubleToString(InpSLATRMax/10.0*atr,5)," spr=",DoubleToString(spr,5)," tp1=",DoubleToString(tp1,5)," tp2=",DoubleToString(tp2,5));
   if(risk<=0||risk>InpSLATRMax/10.0*atr)return;
   if(spr>risk*InpMaxSpreadPct||spr>InpMaxSpreadPts)return;
   if(tp1<=entry)return;
   if((bullSetup&&tp2<=entry)||(!bullSetup&&tp2>=entry))return;

   datetime exp=TimeCurrent()+3*PeriodSeconds(_Period);
   bool ok;
   if(bullSetup) ok=trade.BuyStop(InpLot,entry,_Symbol,sl,tp2,ORDER_TIME_SPECIFIED,exp,"VPA_RET");
   else ok=trade.SellStop(InpLot,entry,_Symbol,sl,tp2,ORDER_TIME_SPECIFIED,exp,"VPA_RET");
   if(ok&&trade.ResultRetcode()==TRADE_RETCODE_PLACED){
      Print("VOL_ORDER_OK ",_Symbol," ret=",trade.ResultRetcode());
      double tv=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_VALUE);
      double ts=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_SIZE);
      riskMoney=(ts>0)?(risk/ts)*tv*InpLot:risk*InpLot*100.0;
      partialDone=false;entryTime=TimeCurrent();posDir=bullSetup?1:-1;tradesToday++;setupActive=false;
      Print("VOL_ORDER ",_Symbol," dir=",posDir," risk$=",DoubleToString(riskMoney,2));
   }
}
