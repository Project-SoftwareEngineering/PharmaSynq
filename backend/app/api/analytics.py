from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_, desc, extract
from datetime import datetime, timedelta, date
from typing import Optional
from app.database import get_db
from app.models import Medicine, Sale, SalesItem, WholesalerBill
# from app.utils.auth import get_current_active_user  # Disabled for simple auth

router = APIRouter()

@router.get("/profit-analysis")
def get_profit_analysis(
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    db: Session = Depends(get_db)
):
    """Get comprehensive profit analysis"""
    
    # Parse dates
    if start_date:
        start = datetime.strptime(start_date, "%Y-%m-%d")
    else:
        start = datetime.now() - timedelta(days=30)
    
    if end_date:
        end = datetime.strptime(end_date, "%Y-%m-%d")
    else:
        end = datetime.now()
    
    # Get sales in date range
    sales_data = db.query(
        func.sum(SalesItem.subtotal).label('total_revenue'),
        func.sum(SalesItem.quantity_sold).label('total_units_sold'),
        func.count(func.distinct(Sale.id)).label('total_transactions')
    ).join(
        Sale, SalesItem.sale_id == Sale.id
    ).filter(
        and_(
            Sale.sold_at >= start,
            Sale.sold_at <= end
        )
    ).first()
    
    # Calculate costs (using medicine cost prices)
    cost_data = db.query(
        func.sum(Medicine.cost_price_with_tax * SalesItem.quantity_sold).label('total_cost')
    ).join(
        SalesItem, Medicine.id == SalesItem.medicine_id
    ).join(
        Sale, SalesItem.sale_id == Sale.id
    ).filter(
        and_(
            Sale.sold_at >= start,
            Sale.sold_at <= end
        )
    ).first()
    
    total_revenue = float(sales_data.total_revenue or 0)
    total_cost = float(cost_data.total_cost or 0)
    total_profit = total_revenue - total_cost
    profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0
    
    # Get top profitable medicines
    top_profit_medicines = db.query(
        Medicine.medicine_name,
        Medicine.manufacturer,
        func.sum(SalesItem.quantity_sold).label('units_sold'),
        func.sum(SalesItem.subtotal).label('revenue'),
        func.sum((SalesItem.selling_price_per_unit - Medicine.cost_price_with_tax) * SalesItem.quantity_sold).label('profit')
    ).join(
        SalesItem, Medicine.id == SalesItem.medicine_id
    ).join(
        Sale, SalesItem.sale_id == Sale.id
    ).filter(
        and_(
            Sale.sold_at >= start,
            Sale.sold_at <= end
        )
    ).group_by(
        Medicine.id, Medicine.medicine_name, Medicine.manufacturer
    ).order_by(
        desc('profit')
    ).limit(10).all()
    
    return {
        "period": {
            "start_date": start.strftime("%Y-%m-%d"),
            "end_date": end.strftime("%Y-%m-%d"),
            "days": (end - start).days + 1
        },
        "summary": {
            "total_revenue": round(total_revenue, 2),
            "total_cost": round(total_cost, 2),
            "total_profit": round(total_profit, 2),
            "profit_margin_percentage": round(profit_margin, 2),
            "total_transactions": sales_data.total_transactions or 0,
            "total_units_sold": sales_data.total_units_sold or 0,
            "average_transaction_value": round(total_revenue / sales_data.total_transactions, 2) if sales_data.total_transactions else 0
        },
        "top_profitable_medicines": [
            {
                "medicine_name": m.medicine_name,
                "manufacturer": m.manufacturer,
                "units_sold": m.units_sold,
                "revenue": round(float(m.revenue), 2),
                "profit": round(float(m.profit), 2),
                "profit_margin": round((float(m.profit) / float(m.revenue) * 100), 2) if m.revenue else 0
            }
            for m in top_profit_medicines
        ]
    }

@router.get("/sales-trends")
def get_sales_trends(
    period: str = Query("daily", description="daily, weekly, or monthly"),
    days: int = Query(30, description="Number of days to analyze"),
    db: Session = Depends(get_db)
):
    """Get sales trends over time"""
    
    start_date = datetime.now() - timedelta(days=days)
    
    if period == "daily":
        # Daily sales
        sales_by_day = db.query(
            func.date(Sale.sold_at).label('date'),
            func.count(Sale.id).label('transactions'),
            func.sum(Sale.total_final_amount).label('revenue'),
            func.sum(SalesItem.quantity_sold).label('units_sold')
        ).join(
            SalesItem, Sale.id == SalesItem.sale_id
        ).filter(
            Sale.sold_at >= start_date
        ).group_by(
            func.date(Sale.sold_at)
        ).order_by(
            func.date(Sale.sold_at)
        ).all()
        
        return {
            "period": period,
            "data": [
                {
                    "date": str(day.date),
                    "transactions": day.transactions,
                    "revenue": float(day.revenue),
                    "units_sold": day.units_sold,
                    "avg_transaction_value": float(day.revenue) / day.transactions if day.transactions else 0
                }
                for day in sales_by_day
            ]
        }
    
    elif period == "weekly":
        # Weekly sales
        sales_by_week = db.query(
            extract('week', Sale.sold_at).label('week'),
            extract('year', Sale.sold_at).label('year'),
            func.count(Sale.id).label('transactions'),
            func.sum(Sale.total_final_amount).label('revenue'),
            func.sum(SalesItem.quantity_sold).label('units_sold')
        ).join(
            SalesItem, Sale.id == SalesItem.sale_id
        ).filter(
            Sale.sold_at >= start_date
        ).group_by(
            extract('year', Sale.sold_at),
            extract('week', Sale.sold_at)
        ).order_by(
            extract('year', Sale.sold_at),
            extract('week', Sale.sold_at)
        ).all()
        
        return {
            "period": period,
            "data": [
                {
                    "week": f"{int(week.year)}-W{int(week.week):02d}",
                    "transactions": week.transactions,
                    "revenue": float(week.revenue),
                    "units_sold": week.units_sold
                }
                for week in sales_by_week
            ]
        }
    
    else:  # monthly
        # Monthly sales
        sales_by_month = db.query(
            extract('month', Sale.sold_at).label('month'),
            extract('year', Sale.sold_at).label('year'),
            func.count(Sale.id).label('transactions'),
            func.sum(Sale.total_final_amount).label('revenue'),
            func.sum(SalesItem.quantity_sold).label('units_sold')
        ).join(
            SalesItem, Sale.id == SalesItem.sale_id
        ).filter(
            Sale.sold_at >= start_date
        ).group_by(
            extract('year', Sale.sold_at),
            extract('month', Sale.sold_at)
        ).order_by(
            extract('year', Sale.sold_at),
            extract('month', Sale.sold_at)
        ).all()
        
        return {
            "period": period,
            "data": [
                {
                    "month": f"{int(month.year)}-{int(month.month):02d}",
                    "transactions": month.transactions,
                    "revenue": float(month.revenue),
                    "units_sold": month.units_sold
                }
                for month in sales_by_month
            ]
        }

@router.get("/inventory-value")
def get_inventory_value(
    db: Session = Depends(get_db)
):
    """Get current inventory value analysis"""
    
    # Total inventory value at cost price
    total_cost_value = db.query(
        func.sum(Medicine.cost_price_with_tax * Medicine.quantity_in_stock).label('total_cost')
    ).filter(
        Medicine.quantity_in_stock > 0
    ).scalar() or 0
    
    # Total inventory value at MRP
    total_mrp_value = db.query(
        func.sum(Medicine.mrp * Medicine.quantity_in_stock).label('total_mrp')
    ).filter(
        Medicine.quantity_in_stock > 0
    ).scalar() or 0
    
    # Category-wise breakdown
    category_breakdown = db.query(
        Medicine.category,
        func.count(Medicine.id).label('item_count'),
        func.sum(Medicine.quantity_in_stock).label('total_units'),
        func.sum(Medicine.cost_price_with_tax * Medicine.quantity_in_stock).label('cost_value'),
        func.sum(Medicine.mrp * Medicine.quantity_in_stock).label('mrp_value')
    ).filter(
        Medicine.quantity_in_stock > 0
    ).group_by(
        Medicine.category
    ).all()
    
    # Slow moving items (no sales in last 30 days)
    thirty_days_ago = datetime.now() - timedelta(days=30)
    slow_moving = db.query(Medicine).filter(
        and_(
            Medicine.quantity_in_stock > 0,
            ~Medicine.id.in_(
                db.query(SalesItem.medicine_id).join(
                    Sale
                ).filter(
                    Sale.sold_at >= thirty_days_ago
                )
            )
        )
    ).count()
    
    total_cost_value = float(total_cost_value)
    total_mrp_value = float(total_mrp_value)
    potential_profit = total_mrp_value - total_cost_value
    
    return {
        "total_cost_value": round(total_cost_value, 2),
        "total_mrp_value": round(total_mrp_value, 2),
        "potential_profit": round(potential_profit, 2),
        "potential_profit_margin": round((potential_profit / total_mrp_value * 100), 2) if total_mrp_value else 0,
        "slow_moving_items": slow_moving,
        "category_breakdown": [
            {
                "category": cat.category or "Uncategorized",
                "item_count": cat.item_count,
                "total_units": cat.total_units,
                "cost_value": round(float(cat.cost_value or 0), 2),
                "mrp_value": round(float(cat.mrp_value or 0), 2),
                "potential_profit": round(float(cat.mrp_value or 0) - float(cat.cost_value or 0), 2)
            }
            for cat in category_breakdown
        ]
    }

@router.get("/purchase-analysis")
def get_purchase_analysis(
    days: int = Query(30, description="Number of days to analyze"),
    db: Session = Depends(get_db)
):
    """Get purchase/procurement analysis"""
    
    start_date = datetime.now().date() - timedelta(days=days)
    
    # Total purchases
    purchase_summary = db.query(
        func.count(func.distinct(WholesalerBill.bill_no)).label('total_bills'),
        func.sum(WholesalerBill.total_amount).label('total_amount'),
        func.sum(WholesalerBill.quantity_purchased).label('total_quantity')
    ).filter(
        WholesalerBill.purchase_date >= start_date
    ).first()
    
    # Wholesaler-wise breakdown
    wholesaler_breakdown = db.query(
        WholesalerBill.wholesaler_name,
        func.count(func.distinct(WholesalerBill.bill_no)).label('bills_count'),
        func.sum(WholesalerBill.total_amount).label('total_amount'),
        func.sum(WholesalerBill.quantity_purchased).label('total_quantity')
    ).filter(
        WholesalerBill.purchase_date >= start_date
    ).group_by(
        WholesalerBill.wholesaler_name
    ).order_by(
        desc('total_amount')
    ).all()
    
    # Most purchased medicines
    top_purchased = db.query(
        Medicine.medicine_name,
        Medicine.manufacturer,
        func.sum(WholesalerBill.quantity_purchased).label('total_purchased'),
        func.sum(WholesalerBill.total_amount).label('total_spent')
    ).join(
        WholesalerBill, Medicine.id == WholesalerBill.medicine_id
    ).filter(
        WholesalerBill.purchase_date >= start_date
    ).group_by(
        Medicine.id, Medicine.medicine_name, Medicine.manufacturer
    ).order_by(
        desc('total_purchased')
    ).limit(10).all()
    
    return {
        "period_days": days,
        "summary": {
            "total_bills": purchase_summary.total_bills or 0,
            "total_amount": round(float(purchase_summary.total_amount or 0), 2),
            "total_quantity": purchase_summary.total_quantity or 0,
            "average_bill_value": round(float(purchase_summary.total_amount or 0) / purchase_summary.total_bills, 2) if purchase_summary.total_bills else 0
        },
        "wholesaler_breakdown": [
            {
                "wholesaler_name": w.wholesaler_name,
                "bills_count": w.bills_count,
                "total_amount": round(float(w.total_amount), 2),
                "total_quantity": w.total_quantity,
                "average_bill_value": round(float(w.total_amount) / w.bills_count, 2)
            }
            for w in wholesaler_breakdown
        ],
        "top_purchased_medicines": [
            {
                "medicine_name": m.medicine_name,
                "manufacturer": m.manufacturer,
                "total_purchased": m.total_purchased,
                "total_spent": round(float(m.total_spent), 2),
                "average_cost_per_unit": round(float(m.total_spent) / m.total_purchased, 2)
            }
            for m in top_purchased
        ]
    }

@router.get("/performance-metrics")
def get_performance_metrics(
    db: Session = Depends(get_db)
):
    """Get key performance indicators"""
    
    today = datetime.now().date()
    yesterday = today - timedelta(days=1)
    this_week_start = today - timedelta(days=today.weekday())
    this_month_start = today.replace(day=1)
    last_month_start = (this_month_start - timedelta(days=1)).replace(day=1)
    last_month_end = this_month_start - timedelta(days=1)
    
    # Today's metrics
    today_sales = db.query(
        func.count(Sale.id).label('transactions'),
        func.sum(Sale.total_final_amount).label('revenue')
    ).filter(
        func.date(Sale.sold_at) == today
    ).first()
    
    # Yesterday's metrics
    yesterday_sales = db.query(
        func.count(Sale.id).label('transactions'),
        func.sum(Sale.total_final_amount).label('revenue')
    ).filter(
        func.date(Sale.sold_at) == yesterday
    ).first()
    
    # This month's metrics
    this_month_sales = db.query(
        func.count(Sale.id).label('transactions'),
        func.sum(Sale.total_final_amount).label('revenue')
    ).filter(
        func.date(Sale.sold_at) >= this_month_start
    ).first()
    
    # Last month's metrics
    last_month_sales = db.query(
        func.count(Sale.id).label('transactions'),
        func.sum(Sale.total_final_amount).label('revenue')
    ).filter(
        and_(
            func.date(Sale.sold_at) >= last_month_start,
            func.date(Sale.sold_at) <= last_month_end
        )
    ).first()
    
    # Calculate growth percentages
    def calc_growth(current, previous):
        if not previous or previous == 0:
            return 0
        return ((current - previous) / previous) * 100
    
    today_revenue = float(today_sales.revenue or 0)
    yesterday_revenue = float(yesterday_sales.revenue or 0)
    this_month_revenue = float(this_month_sales.revenue or 0)
    last_month_revenue = float(last_month_sales.revenue or 0)
    
    return {
        "today": {
            "transactions": today_sales.transactions or 0,
            "revenue": round(today_revenue, 2),
            "growth_vs_yesterday": round(calc_growth(today_revenue, yesterday_revenue), 2)
        },
        "this_month": {
            "transactions": this_month_sales.transactions or 0,
            "revenue": round(this_month_revenue, 2),
            "growth_vs_last_month": round(calc_growth(this_month_revenue, last_month_revenue), 2),
            "average_daily_revenue": round(this_month_revenue / (today - this_month_start).days, 2) if (today - this_month_start).days > 0 else 0
        },
        "inventory_health": {
            "total_items": db.query(Medicine).filter(Medicine.quantity_in_stock > 0).count(),
            "low_stock_items": db.query(Medicine).filter(
                and_(
                    Medicine.quantity_in_stock <= 10,
                    Medicine.quantity_in_stock > 0
                )
            ).count(),
            "expired_items": db.query(Medicine).filter(
                and_(
                    Medicine.expiry_date < today,
                    Medicine.quantity_in_stock > 0
                )
            ).count()
        }
    }
