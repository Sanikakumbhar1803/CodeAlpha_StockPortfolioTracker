from flask import Flask, render_template, request, redirect, url_for, send_file, flash
import csv


app = Flask(__name__)
app.secret_key = "codealpha123"

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}
company_names = {
    "AAPL": "Apple 🍎",
    "TSLA": "Tesla 🚗",
    "GOOGL": "Google 🌐",
    "MSFT": "Microsoft 🪟",
    "AMZN": "Amazon 📦"
}
portfolio = []


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        stock = request.form["stock"].upper()
        quantity = int(request.form["quantity"])

        if stock in stock_prices:
            value = stock_prices[stock] * quantity

            portfolio.append({
                "stock": stock,
                "company": company_names[stock],
                "price": stock_prices[stock],
                "quantity": quantity,
                "value": value
            })
            flash("✅ Stock added successfully!", "success")
    search = request.args.get("search", "").upper()
    
    if search:
        filtered_portfolio = [
            item for item in portfolio
            if search in item["stock"]
        ]
    else:
        filtered_portfolio = portfolio
    
    total = sum(item["value"] for item in portfolio)
    total_stocks = len(portfolio)

    highest_stock = "-"
    highest_value = 0

    if portfolio:
        highest = max(portfolio, key=lambda x: x["value"])
        highest_stock = highest["stock"]
        highest_value = highest["value"]

    return render_template(
        "index.html",
        portfolio=filtered_portfolio,
        total=total,
        total_stocks=total_stocks,
        highest_stock=highest_stock,
        highest_value=highest_value,
        search=search,
        labels=[item["stock"] for item in portfolio],
        values=[item["value"] for item in portfolio]
)


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(portfolio):
        portfolio.pop(index)
        flash("🗑 Stock deleted successfully!", "danger")
    return redirect(url_for("index"))


@app.route("/reset")
def reset():
    portfolio.clear()
    flash("🔄 Portfolio reset successfully!", "warning")
    return redirect(url_for("index"))


@app.route("/download")
def download():

    with open("portfolio.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Stock", "Price", "Quantity", "Value"])

        for item in portfolio:
            writer.writerow([
                item["stock"],
                item["price"],
                item["quantity"],
                item["value"]
            ])

    return send_file("portfolio.csv", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)