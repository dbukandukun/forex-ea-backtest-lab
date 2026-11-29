//+------------------------------------------------------------------+
//| GoldRangeMR_v1 — mean-reversion (sideways) EA for XAUUSD/GOLD.i#   |
//| Dynamic SL/TP dari ATR + lebar Bollinger band. No grid/martingale. |
//| Target: PF>1.5, WR>60%, 60-1000 trade/bulan.                      |
//+------------------------------------------------------------------+
#property strict
#include <Trade/Trade.mqh>
CTrade trade;

input double  InpLot            = 0.01;      // Fixed lot
input int     InpBBPeriod       = 20;        // Bollinger period
input double  InpBBDev          = 2.0;       // Bollinger deviation
input int     InpRSIPeriod      = 14;        // RSI period
input double  InpRSILow         = 35.0;      // Oversold threshold
input double  InpRSIHigh        = 65.0;      // Overbought threshold
input int     InpATRPeriod      = 14;        // ATR period
input double  InpSL_ATR         = 1.20;      // SL distance = ATR * mult
input double  InpTP_ATR         = 0.80;      // TP distance = ATR * mult
input double  InpFlatRatio      = 1.00;      // |EMA20-EMA50|/ATR max (sideways)
input double  InpBEProfit       = 2.0;       // Move SL to BE above $ profit
input double  InpTrailProfit    = 4.0;       // Start ATR trailing above $ profit
input double  InpTrailATR       = 0.8;       // Trail distance in ATR
input double  InpMaxSpreadPts   = 50;        // Max spread in points
input int     InpMaxTradesDay   = 20;        // Max new entries/day
input int     InpStartHour      = 0;
input int     InpEndHour        = 24;
input int     InpCooldownBars   = 2;
input ulong   InpMagic          = 20261130;

int atrHandle = INVALID_HANDLE;
datetime lastBar = 0;
datetime lastEntryBar = 0;
int tradesToday = 0;
int currentDay = -1;

double ATRVal()
{
   double b[1];
   if(atrHandle == INVALID_HANDLE || CopyBuffer(atrHandle, 0, 1, 1, b) < 1) return 0.0;
   return b[0];
}

double EMAVal(int period, int shift)
{
   int count = period + 30;
   double a[];
   ArraySetAsSeries(a, true);
   if(CopyClose(_Symbol, _Period, shift, count, a) < period) return 0.0;
   double k = 2.0 / (period + 1.0), e = 0.0;
   for(int i = count - 1; i >= 0; i--) e += a[i];
   e /= (double)count;
   for(int i = count - 2; i >= 0; i--) e = a[i] * k + e * (1.0 - k);
   return e;
}

double RSIVal(int period, int shift)
{
   double g = 0.0, l = 0.0;
   for(int i = shift + period; i > shift; i--)
   {
      double d = iClose(_Symbol, _Period, i - 1) - iClose(_Symbol, _Period, i);
      if(d > 0) g += d; else l -= d;
   }
   g /= (double)period; l /= (double)period;
   if(l == 0.0) return 100.0;
   double rs = g / l;
   return 100.0 - 100.0 / (1.0 + rs);
}

void Bands(int period, double dev, int shift, double &upper, double &mid, double &lower)
{
   mid = 0.0;
   for(int i = shift; i < shift + period; i++) mid += iClose(_Symbol, _Period, i);
   mid /= (double)period;
   double sq = 0.0;
   for(int i = shift; i < shift + period; i++)
   {
      double d = iClose(_Symbol, _Period, i) - mid;
      sq += d * d;
   }
   double sd = MathSqrt(sq / (double)period);
   upper = mid + dev * sd;
   lower = mid - dev * sd;
}

int CountTodayDeals()
{
   int c = 0;
   datetime t0 = StringToTime(TimeToString(TimeCurrent(), TIME_DATE));
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
   {
      ulong t = HistoryDealGetTicket(i);
      if(t == 0) continue;
      if((ulong)HistoryDealGetInteger(t, DEAL_MAGIC) != InpMagic) continue;
      if(HistoryDealGetInteger(t, DEAL_TIME) < t0) break;
      if(HistoryDealGetInteger(t, DEAL_ENTRY) == DEAL_ENTRY_IN) c++;
   }
   return c;
}

void ManageOpen()
{
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double pt = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   double atr = ATRVal();
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0 || !PositionSelectByTicket(ticket)) continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      double profit = PositionGetDouble(POSITION_PROFIT);
      double sl = PositionGetDouble(POSITION_SL);
      double tp = PositionGetDouble(POSITION_TP);
      double op = PositionGetDouble(POSITION_PRICE_OPEN);
      long type = PositionGetInteger(POSITION_TYPE);
      double newsl = sl;
      if(type == POSITION_TYPE_BUY)
      {
         if(profit > InpBEProfit && (sl == 0.0 || sl < op)) newsl = op + 10.0 * pt;
         if(profit > InpTrailProfit && atr > 0.0) newsl = MathMax(newsl, bid - atr * InpTrailATR);
         if(newsl > sl && newsl > 0.0 && newsl < bid - pt)
            trade.PositionModify(ticket, NormalizeDouble(newsl, _Digits), tp);
      }
      else
      {
         if(profit > InpBEProfit && (sl == 0.0 || sl > op)) newsl = op - 10.0 * pt;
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

void OnDeinit(const int reason) { if(atrHandle != INVALID_HANDLE) IndicatorRelease(atrHandle); }

void OnTick()
{
   ManageOpen();
   datetime t1 = iTime(_Symbol, _Period, 1);
   if(t1 == lastBar) return;
   lastBar = t1;

   int day = TimeDay(TimeCurrent());
   if(day != currentDay) { currentDay = day; tradesToday = CountTodayDeals(); }
   MqlDateTime st; TimeToStruct(TimeCurrent(), st);
   if(st.hour < InpStartHour || st.hour >= InpEndHour) return;
   if(tradesToday >= InpMaxTradesDay) return;
   if(lastEntryBar != 0 && (t1 - lastEntryBar) / PeriodSeconds(_Period) < InpCooldownBars) return;
   if(SymbolInfoInteger(_Symbol, SYMBOL_SPREAD) > InpMaxSpreadPts) return;

   double atr = ATRVal();
   if(atr <= 0.0) return;
   double e20 = EMAVal(20, 1), e50 = EMAVal(50, 1);
   if(e20 == 0.0 || e50 == 0.0) return;
   if(MathAbs(e20 - e50) / atr > InpFlatRatio) return;   // hanya sideways

   double up, mid, lo;
   Bands(InpBBPeriod, InpBBDev, 1, up, mid, lo);
   double rsi = RSIVal(InpRSIPeriod, 1);
   double c1 = iClose(_Symbol, _Period, 1);
   double pt = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   long stops = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL);
   double minDist = MathMax((double)stops + 2.0, 30.0) * pt;

   // SL/TP dinamis: ATR + lebar band, dibatasi oleh level stop broker
   double width = up - lo;
   double slDist = MathMax(atr * InpSL_ATR, width * 0.20);
   double tpDist = MathMin(atr * InpTP_ATR, width * 0.50);
   if(slDist < minDist) slDist = minDist;
   if(tpDist < minDist) tpDist = minDist;

   bool buy = (c1 < lo && rsi < InpRSILow);
   bool sell = (c1 > up && rsi > InpRSIHigh);
   if(!buy && !sell) return;

   if(buy)
   {
      double sl = NormalizeDouble(c1 - slDist, _Digits);
      double tp = NormalizeDouble(c1 + tpDist, _Digits);
      if(trade.Buy(InpLot, _Symbol, 0.0, sl, tp) && trade.ResultRetcode() == TRADE_RETCODE_DONE)
      { tradesToday++; lastEntryBar = t1; }
   }
   else
   {
      double sl = NormalizeDouble(c1 + slDist, _Digits);
      double tp = NormalizeDouble(c1 - tpDist, _Digits);
      if(trade.Sell(InpLot, _Symbol, 0.0, sl, tp) && trade.ResultRetcode() == TRADE_RETCODE_DONE)
      { tradesToday++; lastEntryBar = t1; }
   }
}
