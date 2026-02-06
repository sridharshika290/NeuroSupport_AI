from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px

from model import process_tickets

app = Flask(__name__)

processed_df = None

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    global processed_df

    file = request.files["file"]
    df = pd.read_csv(file)

    processed_df = process_tickets(df)

    sentiment_fig = px.pie(processed_df, names="sentiment",
                           title="Customer Sentiment")

    urgency_fig = px.bar(processed_df, x="urgency",
                         title="Urgency Levels",
                         color="urgency")

    category_fig = px.bar(processed_df, x="category",
                          title="Ticket Categories",
                          color="category")

    escalation_fig = px.pie(processed_df, names="escalation_risk",
                            title="Escalation Risk")

    heatmap = px.density_heatmap(
        processed_df,
        x="category",
        y="urgency",
        title="Complaint Density Heatmap",
        color_continuous_scale="Viridis"
    )

    total = len(processed_df)
    high = len(processed_df[processed_df["urgency"]=="High"])
    negative = len(processed_df[processed_df["sentiment"]=="Negative"])

    if high > total*0.4:
        system_status="CRITICAL"
    elif negative > total*0.5:
        system_status="UNSTABLE"
    else:
        system_status="STABLE"

    insights=f"""
Total Tickets: {total}
High Urgency: {high}
Negative Customers: {negative}
System Health: {system_status}
"""

    return render_template(
        "dashboard.html",
        tables=processed_df.to_html(classes="data", index=False),
        sentiment_chart=sentiment_fig.to_html(full_html=False),
        urgency_chart=urgency_fig.to_html(full_html=False),
        category_chart=category_fig.to_html(full_html=False),
        escalation_chart=escalation_fig.to_html(full_html=False),
        heatmap_chart=heatmap.to_html(full_html=False),
        insights=insights
    )


@app.route("/ask", methods=["POST"])
def ask():
    global processed_df
    q = request.form.get("q").lower()

    if "urgent" in q:
        res = processed_df[processed_df["urgency"]=="High"]
    elif "angry" in q or "negative" in q:
        res = processed_df[processed_df["sentiment"]=="Negative"]
    elif "refund" in q:
        res = processed_df[processed_df["category"]=="Billing"]
    elif "churn" in q:
        res = processed_df[processed_df["churn_risk"]=="High"]
    else:
        res = processed_df.head(20)

    return res.to_html(index=False)


@app.route("/download")
def download():
    global processed_df
    processed_df.to_csv("annotated_tickets.csv", index=False)
    return "Annotated dataset saved as annotated_tickets.csv"


@app.route("/live")
def live():
    global processed_df
    sample = processed_df.sample(20)
    return sample.to_html(index=False)


if __name__ == "__main__":
    app.run(debug=True)
