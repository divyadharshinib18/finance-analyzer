from flask import Flask, render_template, request

app = Flask(__name__)

expenses = []
budget = 0

@app.route("/", methods=["GET", "POST"])
def index():

    global budget

    if request.method == "POST":

        if "budget" in request.form:
            budget = int(request.form["budget"])

        elif "category" in request.form:
            category = request.form["category"]
            amount = int(request.form["amount"])

            expenses.append({
                "category": category,
                "amount": amount
            })

    total = sum(e["amount"] for e in expenses)

    highest = "None"
    if expenses:
        highest = max(expenses, key=lambda x: x["amount"])["category"]

    categories = [e["category"] for e in expenses]
    amounts = [e["amount"] for e in expenses]

    remaining = 0
    warning = ""

    if budget > 0:
        remaining = budget - total
        percent = (total / budget) * 100

        if percent >= 80:
            warning = "⚠ Warning: You have used more than 80% of your budget!"

    return render_template(
        "index.html",
        total=total,
        highest=highest,
        expenses=expenses,
        categories=categories,
        amounts=amounts,
        budget=budget,
        remaining=remaining,
        warning=warning
    )

if __name__ == "__main__":
    app.run(debug=True)