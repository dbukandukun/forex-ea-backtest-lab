//+------------------------------------------------------------------+
//| GoldPivotTrend v1 — trend-filtered pullback EA for XAUUSD/GOLD.i# |
//| Target: PF>1.5, WR>60%, 60-1000 closed trades/month               |
//| No martingale, no grid. Every position has broker-side SL/TP.     |
//+------------------------------------------------------------------+
#property strict
#include <Trade/Trade.mqh>
CTrade trade;

input double  InpLot             = 0.01;       // Fixed lot
input int     InpATRPeriod       = 14;         // ATR period (entry TF)
input double  InpATRSL           = 1.50;       // SL = ATR * mult
input double  InpRR              = 1.20;       // TP = SL distance * RR
input int     InpTrendFast       = 20;         // H1 EMA fast
input int     InpTrendSlow       = 50;         // H1 EMA slow
input ENUM_TIMEFRAMES InpTrendTF = PERIOD_H1; // Trend timeframe
input int     InpEntryEMA        = 20;         // Entry EMA period
input double  InpMaxSpreadPoints = 50;         // Max spread (points)
input int     InpMaxTradesPerDay = 20;         // Max new entries/day
input int     InpStartHour       = 0;          // Session start (broker hour)
input int     InpEndHour         = 24;         // Session end (broker hour)
input int     InpCooldownBars    = 2;          // Bars between entries
input double  InpBEProfit        = 2.0;        // Move SL to BE above $ profit
input double  InpTrailProfit     = 5.0;        // Start ATR trailing above $ profit
input double  InpTrailATR        = 1.0;        // Trail distance in ATR
input ulong   InpMagic           = 20261129;   // Magic

int    atrHandle = INVALID_HANDLE;
datetime lastBar = 0;
datetime lastEntryBar = 0;
int    tradesToday = 0;
int    currentDay = -1;

double ManualEMA(ENUM_TIMEFRAMES tf, int period, int shift)
{
   int count = period + 30;
   double arr[];
   ArraySetAsSeries(arr, true);
   if(CopyClose(_Symbol, tf, shift, count, arr) < period) return 0.0;
   double k = 2.0 / (period + 1.0);
   double ema = 0.0;
   for(int i = count - 1; i >= 0; i--) ema += arr[i];
   ema /= (double)count;
   for(int i = count - 2; i >= 0; i--) ema = arr[i] * k + ema * (1.0 - k);
   return ema;
}

double ATRValue()
{
   double b[1];
   if(atrHandle == INVALID_HANDLE) return 0.0;
   if(CopyBuffer(atrHandle, 0, 1, 1, b) < 1) return 0.0;
   return b[0];
}

int CountTodayDeals()
{
   int c = 0;
   datetime t0 = StringToTime(TimeToString(TimeCurrent(), TIME_DATE));
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = HistoryDealGetTicket(i);
      if(ticket == 0) continue;
      if((ulong)HistoryDealGetInteger(ticket, DEAL_MAGIC) != InpMagic) continue;
      if(HistoryDealGetInteger(ticket, DEAL_TIME) < t0) break;
      if(HistoryDealGetInteger(ticket, DEAL_ENTRY) == DEAL_ENTRY_IN) c++;
   }
   return c;
}

void ManageOpen()
{
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double pt = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   double atr = ATRValue();
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(!PositionSelectByTicket(ticket)) continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      double profit = PositionGetDouble(POSITION_PROFIT);
      double sl = PositionGetDouble(POSITION_SL);
      double tp = PositionGetDouble(POSITION_TP);
      long type = PositionGetInteger(POSITION_TYPE);
      double newsl = sl;
      if(type == POSITION_TYPE_BUY)
      {
         if(profit > InpBEProfit && (sl == 0.0 || sl < PositionGetDouble(POSITION_PRICE_OPEN)))
            newsl = PositionGetDouble(POSITION_PRICE_OPEN) + 10.0 * pt;
         if(profit > InpTrailProfit && atr > 0.0)
            newsl = MathMax(newsl, bid - atr * InpTrailATR);
         if(newsl > sl && newsl > 0.0 && newsl < bid - pt)
            trade.PositionModify(ticket, NormalizeDouble(newsl, _Digits), tp);
      }
      else if(type == POSITION_TYPE_SELL)
      {
         if(profit > InpBEProfit && (sl == 0.0 || sl > PositionGetDouble(POSITION_PRICE_OPEN)))
            newsl = PositionGetDouble(POSITION_PRICE_OPEN) - 10.0 * pt;
         if(profit > InpTrailProfit && atr > 0.0)
            newsl = (newsl == 0.0) ? ask + atr * InpTrailATR : MathMin(newsl, ask + atr * InpTrailATR);
         if((newsl < sl || sl == 0.0) && newsl > 0.0 && newsl > ask + pt)
            trade.PositionModify(ticket, NormalizeDouble(newsl, _Digits), tp);
      }
   }
}

int OnInit()
{
   atrHandle = iATR(_Symbol, _Period, InpATRPeriod);
   if(atrHandle == INVALID_HANDLE) return INIT_FAILED;
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetDeviationInPoints(30);
   trade.SetTypeFillingBySymbol(_Symbol);
   return INIT_SUCCEEDED;
}

void OnDeinit(const int reason)
{
   if(atrHandle != INVALID_HANDLE) IndicatorRelease(atrHandle);
}

void OnTick()
{
   ManageOpen();
   datetime t1 = iTime(_Symbol, _Period, 1);
   if(t1 == lastBar) return;
   lastBar = t1;

   MqlDateTime st;
   TimeToStruct(TimeCurrent(), st);
   int day = st.day;
   if(day != currentDay)
   {
      currentDay = day;
      tradesToday = CountTodayDeals();
   }

   if(st.hour < InpStartHour || st.hour >= InpEndHour) return;
   if(tradesToday >= InpMaxTradesPerDay) return;
   if(lastEntryBar != 0 && (t1 - lastEntryBar) / PeriodSeconds(_Period) < InpCooldownBars) return;

   long spread = SymbolInfoInteger(_Symbol, SYMBOL_SPREAD);
   if(spread > InpMaxSpreadPoints) return;

   double atr = ATRValue();
   if(atr <= 0.0) return;

   double eFast1 = ManualEMA(InpTrendTF, InpTrendFast, 1);
   double eSlow1 = ManualEMA(InpTrendTF, InpTrendSlow, 1);
   double eEntry1 = ManualEMA(_Period, InpEntryEMA, 1);
   if(eFast1 == 0.0 || eSlow1 == 0.0 || eEntry1 == 0.0) return;

   double o1 = iOpen(_Symbol, _Period, 1);
   double c1 = iClose(_Symbol, _Period, 1);
   double l1 = iLow(_Symbol, _Period, 1);
   double h1 = iHigh(_Symbol, _Period, 1);

   double pt = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   long stops = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL);
   double minDist = MathMax((double)stops + 2.0, 30.0) * pt;

   bool buy = (eFast1 > eSlow1 && c1 > o1 && l1 <= eEntry1 && c1 > eEntry1);
   bool sell = (eFast1 < eSlow1 && c1 < o1 && h1 >= eEntry1 && c1 < eEntry1);
   if(!buy && !sell) return;

   double dist = atr * InpATRSL;
   if(dist < minDist) dist = minDist;
   double sl, tp;
   if(buy)
   {
      sl = NormalizeDouble(c1 - dist, _Digits);
      tp = NormalizeDouble(c1 + dist * InpRR, _Digits);
      if(trade.Buy(InpLot, _Symbol, 0.0, sl, tp) && trade.ResultRetcode() == TRADE_RETCODE_DONE)
      {
         tradesToday++;
         lastEntryBar = t1;
      }
   }
   else
   {
      sl = NormalizeDouble(c1 + dist, _Digits);
      tp = NormalizeDouble(c1 - dist * InpRR, _Digits);
      if(trade.Sell(InpLot, _Symbol, 0.0, sl, tp) && trade.ResultRetcode() == TRADE_RETCODE_DONE)
      {
         tradesToday++;
         lastEntryBar = t1;
      }
   }
}
