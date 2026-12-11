"""Profit Margin Calculator — gross margin, net margin and markup for a business."""
import sys


def margins(revenue, cogs, expenses):
    gross_profit = revenue - cogs
    net_profit = gross_profit - expenses
    gross_pct = (gross_profit / revenue * 100) if revenue else 0
    net_pct = (net_profit / revenue * 100) if revenue else 0
    markup = ((revenue - cogs) / cogs * 100) if cogs else 0
    return gross_profit, net_profit, gross_pct, net_pct, markup


def demo():
    rev, cogs, exp = 500000.0, 300000.0, 120000.0
    gp, np_, gpc, npc, mk = margins(rev, cogs, exp)
    print("=== Profit Margin Calculator (demo) ===")
    print(f"Revenue:       Rs {rev:,.0f}")
    print(f"COGS:          Rs {cogs:,.0f}")
    print(f"Expenses:      Rs {exp:,.0f}")
    print(f"Gross profit:  Rs {gp:,.0f} ({gpc:.1f}%)")
    print(f"Net profit:    Rs {np_:,.0f} ({npc:.1f}%)")
    print(f"Markup on cost: {mk:.1f}%")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Profit Margin Calculator ===")
    revenue = float(input("Total revenue (Rs): "))
    cogs = float(input("Cost of goods sold (Rs): "))
    expenses = float(input("Operating expenses (Rs): "))
    gp, np_, gpc, npc, mk = margins(revenue, cogs, expenses)
    print(f"\nGross profit: Rs {gp:,.2f}  ({gpc:.1f}% margin)")
    print(f"Net profit:   Rs {np_:,.2f}  ({npc:.1f}% margin)")
    print(f"Markup on cost: {mk:.1f}%")
    if npc < 0:
        print("You are losing money — raise prices or cut costs.")
    elif npc < 10:
        print("Thin margins — look for cheaper suppliers or higher prices.")
    else:
        print("Healthy margins. Keep it up!")


if __name__ == "__main__":
    main()
