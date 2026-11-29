//+------------------------------------------------------------------+
//| GoldRSI_BBMA_RF_v1 — RSI + Bollinger + MA + Range Filter (M5/M15)  |
//| Sideways/mean-reversion. SL/TP dinamis per entry dari ATR + BB.   |
//+------------------------------------------------------------------+
#property strict
#include <Trade/Trade.mqh>
CTrade trade;

input double  InpLot           = 0.01;
input int     InpBBPeriod      = 20;
input double  InpBBDev         = 2.0;
input int     InpRSIPeriod     = 14;
input double  InpRSILow        = 30.0;
input double  InpRSIHigh       = 70.0;
input int     InpMAFast        = 20;      // BBMA fast
input int     InpMASlow        = 50;      // BBMA slow
input double  InpRFMax         = 0.8;     // Range Filter: |MAf-MAs|/ATR max
input int     InpATRPeriod     = 14;
input double  InpSL_ATR        = 1.0;
input double  InpTP_ATR        = 1.2;
input double  InpBEProfit      = 2.0;
input double  InpTrailProfit   = 4.0;
input double  InpTrailATR      = 0.8;
input double  InpMaxSpreadPts  = 50;
input int     InpMaxTradesDay  = 20;
input int     InpStartHour     = 0;
input int     InpEndHour       = 24;
input int     InpCooldownBars  = 2;
input ulong   InpMagic         = 20261130;

int atrHandle=INVALID_HANDLE; datetime lastBar=0,lastEntryBar=0;
int tradesToday=0,currentDay=-1;

double ATRVal(){double b[1];return (atrHandle!=INVALID_HANDLE && CopyBuffer(atrHandle,0,1,1,b)>0)?b[0]:0.0;}
double EMAVal(int p,int s){int c=p+30;double a[];ArraySetAsSeries(a,true);if(CopyClose(_Symbol,_Period,s,c,a)<p)return 0.0;
   double k=2.0/(p+1),e=0;for(int i=c-1;i>=0;i--)e+=a[i];e/=c;for(int i=c-2;i>=0;i--)e=a[i]*k+e*(1-k);return e;}
double RSIVal(int p,int s){double g=0,l=0;for(int i=s+p;i>s;i--){double d=iClose(_Symbol,_Period,i-1)-iClose(_Symbol,_Period,i);if(d>0)g+=d;else l-=d;}
   g/=p;l/=p;if(l==0)return 100;return 100-100/(1+g/l);}
void Bands(int p,double dev,int s,double &u,double &m,double &d){m=0;for(int i=s;i<s+p;i++)m+=iClose(_Symbol,_Period,i);m/=p;
   double q=0;for(int i=s;i<s+p;i++){double x=iClose(_Symbol,_Period,i)-m;q+=x*x;}
   double sd=MathSqrt(q/p);u=m+dev*sd;d=m-dev*sd;}
int CountToday(){int c=0;datetime t0=StringToTime(TimeToString(TimeCurrent(),TIME_DATE));
   for(int i=HistoryDealsTotal()-1;i>=0;i--){ulong t=HistoryDealGetTicket(i);if(!t)continue;
      if((ulong)HistoryDealGetInteger(t,DEAL_MAGIC)!=InpMagic)continue;
      if(HistoryDealGetInteger(t,DEAL_TIME)<t0)break;
      if(HistoryDealGetInteger(t,DEAL_ENTRY)==DEAL_ENTRY_IN)c++;}return c;}
void Manage(){double bid=SymbolInfoDouble(_Symbol,SYMBOL_BID),ask=SymbolInfoDouble(_Symbol,SYMBOL_ASK);
   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT),atr=ATRVal();
   for(int i=PositionsTotal()-1;i>=0;i--){ulong t=PositionGetTicket(i);if(!t||!PositionSelectByTicket(t))continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC)!=InpMagic)continue;
      if(PositionGetString(POSITION_SYMBOL)!=_Symbol)continue;
      double pr=PositionGetDouble(POSITION_PROFIT),sl=PositionGetDouble(POSITION_SL),tp=PositionGetDouble(POSITION_TP);
      double op=PositionGetDouble(POSITION_PRICE_OPEN);long ty=PositionGetInteger(POSITION_TYPE);double ns=sl;
      if(ty==POSITION_TYPE_BUY){
         if(pr>InpBEProfit&&(sl==0||sl<op))ns=op+10*pt;
         if(pr>InpTrailProfit&&atr>0)ns=MathMax(ns,bid-atr*InpTrailATR);
         if(ns>sl&&ns>0&&ns<bid-pt)trade.PositionModify(t,NormalizeDouble(ns,_Digits),tp);}
      else{
         if(pr>InpBEProfit&&(sl==0||sl>op))ns=op-10*pt;
         if(pr>InpTrailProfit&&atr>0)ns=(ns==0)?ask+atr*InpTrailATR:MathMin(ns,ask+atr*InpTrailATR);
         if((ns<sl||sl==0)&&ns>0&&ns>ask+pt)trade.PositionModify(t,NormalizeDouble(ns,_Digits),tp);}}}
int OnInit(){atrHandle=iATR(_Symbol,_Period,InpATRPeriod);if(atrHandle==INVALID_HANDLE)return INIT_FAILED;
   trade.SetExpertMagicNumber(InpMagic);trade.SetDeviationInPoints(30);trade.SetTypeFillingBySymbol(_Symbol);return INIT_SUCCEEDED;}
void OnDeinit(const int r){if(atrHandle!=INVALID_HANDLE)IndicatorRelease(atrHandle);}
void OnTick(){Manage();datetime t1=iTime(_Symbol,_Period,1);if(t1==lastBar)return;lastBar=t1;
   MqlDateTime st; TimeToStruct(TimeCurrent(),st);
   int d=st.day; if(d!=currentDay){currentDay=d;tradesToday=CountToday();}
   if(st.hour<InpStartHour||st.hour>=InpEndHour)return;
   if(tradesToday>=InpMaxTradesDay)return;
   if(lastEntryBar!=0&&(t1-lastEntryBar)/PeriodSeconds(_Period)<InpCooldownBars)return;
   if(SymbolInfoInteger(_Symbol,SYMBOL_SPREAD)>InpMaxSpreadPts)return;
   double atr=ATRVal();if(atr<=0)return;
   double mf=EMAVal(InpMAFast,1),ms=EMAVal(InpMASlow,1);if(mf==0||ms==0)return;
   if(MathAbs(mf-ms)/atr>InpRFMax)return;                 // Range Filter
   double u,m,l;Bands(InpBBPeriod,InpBBDev,1,u,m,l);
   double r=RSIVal(InpRSIPeriod,1),c=iClose(_Symbol,_Period,1);
   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
   long stops=SymbolInfoInteger(_Symbol,SYMBOL_TRADE_STOPS_LEVEL);
   double minD=MathMax((double)stops+2.0,30.0)*pt;
   double sd=MathMax(atr*InpSL_ATR,(u-l)*0.20),td=MathMin(atr*InpTP_ATR,(u-l)*0.50);
   if(sd<minD)sd=minD;if(td<minD)td=minD;
   bool buy=(c<l&&r<InpRSILow),sell=(c>u&&r>InpRSIHigh);
   if(buy){double sl=NormalizeDouble(c-sd,_Digits),tp=NormalizeDouble(c+td,_Digits);
      if(trade.Buy(InpLot,_Symbol,0,sl,tp)&&trade.ResultRetcode()==TRADE_RETCODE_DONE){tradesToday++;lastEntryBar=t1;}}
   if(sell){double sl=NormalizeDouble(c+sd,_Digits),tp=NormalizeDouble(c-td,_Digits);
      if(trade.Sell(InpLot,_Symbol,0,sl,tp)&&trade.ResultRetcode()==TRADE_RETCODE_DONE){tradesToday++;lastEntryBar=t1;}}
}
