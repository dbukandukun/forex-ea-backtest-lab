//+------------------------------------------------------------------+
//| RegimeSwitch_v1 — BULL/BEAR -> trend, SIDEWAYS -> mean reversion |
//| Cocok untuk multiple pairs. Trading TF disarankan M15, bias H1.  |
//+------------------------------------------------------------------+
#property strict
#include <Trade/Trade.mqh>
CTrade trade;

input double  InpLot            = 0.01;
input ENUM_TIMEFRAMES InpRegimeTF = PERIOD_H1;
input int     InpTrendFast      = 20;
input int     InpTrendSlow      = 50;
input double  InpRegimeThreshold= 0.80;     // |EMAf-EMAs|/ATR(H1) min -> trend
input int     InpEntryEMA       = 20;
input int     InpATRPeriod      = 14;
input double  InpTrendSL_ATR    = 1.50;
input double  InpTrendRR        = 1.20;
input double  InpMRSL_ATR       = 1.00;
input double  InpMRTP_ATR       = 1.20;
input int     InpRSIPeriod      = 14;
input double  InpRSILow         = 35.0;
input double  InpRSIHigh        = 65.0;
input int     InpBBPeriod       = 20;
input double  InpBBDev          = 2.0;
input double  InpFlatRatio      = 1.00;
input double  InpBEProfit       = 2.0;
input double  InpTrailProfit    = 4.0;
input double  InpTrailATR       = 0.8;
input double  InpMaxSpreadPts   = 50;
input int     InpMaxTradesDay   = 10;
input int     InpStartHour      = 0;
input int     InpEndHour        = 24;
input int     InpCooldownBars   = 2;
input ulong   InpMagic          = 20261201;

int atrH=INVALID_HANDLE, atrE=INVALID_HANDLE;
datetime lastBar=0,lastEntryBar=0;
int tradesToday=0,currentDay=-1,lastRegime=-1;

double ATRVal(int h,int shift){double b[1];return (h!=INVALID_HANDLE && CopyBuffer(h,0,shift,1,b)>0)?b[0]:0.0;}
double EMAVal(ENUM_TIMEFRAMES tf,int p,int s){
   int c=p+30;double a[];ArraySetAsSeries(a,true);
   if(CopyClose(_Symbol,tf,s,c,a)<p)return 0.0;
   double k=2.0/(p+1),e=0;for(int i=c-1;i>=0;i--)e+=a[i];e/=c;
   for(int i=c-2;i>=0;i--)e=a[i]*k+e*(1-k);return e;}
double RSIVal(int p,int s){
   double g=0,l=0;for(int i=s+p;i>s;i--){double d=iClose(_Symbol,_Period,i-1)-iClose(_Symbol,_Period,i);if(d>0)g+=d;else l-=d;}
   g/=p;l/=p;if(l==0)return 100;return 100-100/(1+g/l);}
void Bands(int p,double dev,int s,double &u,double &m,double &d){
   m=0;for(int i=s;i<s+p;i++)m+=iClose(_Symbol,_Period,i);m/=p;
   double q=0;for(int i=s;i<s+p;i++){double x=iClose(_Symbol,_Period,i)-m;q+=x*x;}
   double sd=MathSqrt(q/p);u=m+dev*sd;d=m-dev*sd;}
int CountToday(){int c=0;datetime t0=StringToTime(TimeToString(TimeCurrent(),TIME_DATE));
   for(int i=HistoryDealsTotal()-1;i>=0;i--){ulong t=HistoryDealGetTicket(i);if(!t)continue;
      if((ulong)HistoryDealGetInteger(t,DEAL_MAGIC)!=InpMagic)continue;
      if(HistoryDealGetInteger(t,DEAL_TIME)<t0)break;
      if(HistoryDealGetInteger(t,DEAL_ENTRY)==DEAL_ENTRY_IN)c++;}return c;}
bool HasOurPosition(){for(int i=PositionsTotal()-1;i>=0;i--){ulong t=PositionGetTicket(i);
   if(t&&PositionSelectByTicket(t)&&(ulong)PositionGetInteger(POSITION_MAGIC)==InpMagic&&PositionGetString(POSITION_SYMBOL)==_Symbol)return true;}return false;}
void Manage(){double bid=SymbolInfoDouble(_Symbol,SYMBOL_BID),ask=SymbolInfoDouble(_Symbol,SYMBOL_ASK);
   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT),atr=ATRVal(atrE,1);
   for(int i=PositionsTotal()-1;i>=0;i--){ulong t=PositionGetTicket(i);if(!t||!PositionSelectByTicket(t))continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC)!=InpMagic||PositionGetString(POSITION_SYMBOL)!=_Symbol)continue;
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
int OnInit(){atrH=iATR(_Symbol,InpRegimeTF,InpATRPeriod);atrE=iATR(_Symbol,_Period,InpATRPeriod);
   if(atrH==INVALID_HANDLE||atrE==INVALID_HANDLE)return INIT_FAILED;
   trade.SetExpertMagicNumber(InpMagic);trade.SetDeviationInPoints(30);trade.SetTypeFillingBySymbol(_Symbol);return INIT_SUCCEEDED;}
void OnDeinit(const int r){if(atrH!=INVALID_HANDLE)IndicatorRelease(atrH);if(atrE!=INVALID_HANDLE)IndicatorRelease(atrE);}
void OnTick(){Manage();datetime t1=iTime(_Symbol,_Period,1);if(t1==lastBar)return;lastBar=t1;
   MqlDateTime st;TimeToStruct(TimeCurrent(),st);int d=st.day;
   if(d!=currentDay){currentDay=d;tradesToday=CountToday();}
   if(st.hour<InpStartHour||st.hour>=InpEndHour)return;
   if(tradesToday>=InpMaxTradesDay||HasOurPosition())return;
   if(lastEntryBar!=0&&(t1-lastEntryBar)/PeriodSeconds(_Period)<InpCooldownBars)return;
   if(SymbolInfoInteger(_Symbol,SYMBOL_SPREAD)>InpMaxSpreadPts)return;

   double ef=EMAVal(InpRegimeTF,InpTrendFast,1),es=EMAVal(InpRegimeTF,InpTrendSlow,1);
   double ah=ATRVal(atrH,1),ae=ATRVal(atrE,1);
   if(ef==0||es==0||ah<=0||ae<=0)return;
   double strength=MathAbs(ef-es)/ah;
   int regime = (strength>InpRegimeThreshold) ? (ef>es?1:2) : 0; // 1=bull 2=bear 0=sideways
   if(regime!=lastRegime){Print("REGIME_SWITCH ",_Symbol," new=",regime," strength=",DoubleToString(strength,3));lastRegime=regime;}

   double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
   long stops=SymbolInfoInteger(_Symbol,SYMBOL_TRADE_STOPS_LEVEL);
   double minD=MathMax((double)stops+2.0,30.0)*pt;
   double o1=iOpen(_Symbol,_Period,1),c1=iClose(_Symbol,_Period,1),h1=iHigh(_Symbol,_Period,1),l1=iLow(_Symbol,_Period,1);
   double em=EMAVal(_Period,InpEntryEMA,1);if(em==0)return;
   bool buy=false,sell=false,trend=false;
   if(regime==1){buy=(c1>o1&&l1<=em&&c1>em);trend=true;}
   else if(regime==2){sell=(c1<o1&&h1>=em&&c1<em);trend=true;}
   else{
      double em50=EMAVal(_Period,50,1);
      if(em50!=0&&MathAbs(em-em50)/ae<=InpFlatRatio){
         double u,m,l;Bands(InpBBPeriod,InpBBDev,1,u,m,l);double r=RSIVal(InpRSIPeriod,1);
         buy=(c1<l&&r<InpRSILow);sell=(c1>u&&r>InpRSIHigh);}}
   if(!buy&&!sell)return;

   double sd,td;
   if(trend){sd=MathMax(ae*InpTrendSL_ATR,minD);td=MathMax(ae*InpTrendSL_ATR*InpTrendRR,minD);}
   else{double width=0,u2,m2,l2;Bands(InpBBPeriod,InpBBDev,1,u2,m2,l2);width=u2-l2;
        sd=MathMax(MathMax(ae*InpMRSL_ATR,width*0.20),minD);
        td=MathMax(MathMin(ae*InpMRTP_ATR,width*0.50),minD);}
   if(buy){double sl=NormalizeDouble(c1-sd,_Digits),tp=NormalizeDouble(c1+td,_Digits);
      if(trade.Buy(InpLot,_Symbol,0,sl,tp)&&trade.ResultRetcode()==TRADE_RETCODE_DONE){tradesToday++;lastEntryBar=t1;}}
   else{double sl=NormalizeDouble(c1+sd,_Digits),tp=NormalizeDouble(c1-td,_Digits);
      if(trade.Sell(InpLot,_Symbol,0,sl,tp)&&trade.ResultRetcode()==TRADE_RETCODE_DONE){tradesToday++;lastEntryBar=t1;}}
}
