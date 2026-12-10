# ==================================================
# MARKETING CAMPAIGN PERFORMANCE ANALYSER
# ==================================================

import csv
import os
import matplotlib.pyplot as plt


CSV_FILE = "campaign_data.csv"


# ==================================================
# 1. INPUT VALIDATION
# ==================================================

def get_number(message, number_type=float):

    while True:
        try:
            value = number_type(input(message))

            if value < 0:
                print("Please enter a positive number.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# ==================================================
# 2. MARKETING CALCULATIONS
# ==================================================

def calculate_ctr(clicks, impressions):
    return (clicks / impressions) * 100


def calculate_cpc(spend, clicks):
    return spend / clicks


def calculate_conversion_rate(conversions, clicks):
    return (conversions / clicks) * 100


def calculate_cpa(spend, conversions):
    return spend / conversions


def calculate_roas(revenue, spend):
    return revenue / spend


# ==================================================
# 3. SAVE CAMPAIGN DATA
# ==================================================

def save_campaign(campaign_data):

    file_exists = os.path.isfile(CSV_FILE)

    fieldnames = [
        "Campaign Name", "Advertising Spend", "Impressions",
        "Clicks", "Conversions", "Revenue", "CTR", "CPC",
        "Conversion Rate", "CPA", "ROAS"
    ]

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writeheader()

        writer.writerow(campaign_data)


# ==================================================
# 4. LOAD SAVED CAMPAIGNS
# ==================================================

def load_campaigns():

    if not os.path.isfile(CSV_FILE):
        return []

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        return list(reader)


# ==================================================
# 5. GENERATE MARKETING RECOMMENDATIONS
# ==================================================

def generate_recommendations(campaign):

    print("\n========== MARKETING RECOMMENDATIONS ==========")

    roas = float(campaign["ROAS"])
    ctr = float(campaign["CTR"])
    conversion_rate = float(campaign["Conversion Rate"])

    recommendations = []

    # ROAS recommendations

    if roas >= 4:
        recommendations.append(
            "Strong ROAS: Consider maintaining or carefully scaling this campaign."
        )

    elif roas >= 2:
        recommendations.append(
            "Moderate ROAS: Review performance to identify opportunities for improvement."
        )

    else:
        recommendations.append(
            "Low ROAS: Review advertising spend, audience targeting and campaign strategy."
        )

    # CTR recommendations

    if ctr < 1:
        recommendations.append(
            "Low CTR: Consider improving advertisement creative and audience targeting."
        )

    else:
        recommendations.append(
            "CTR is above the basic 1% review threshold. Continue monitoring engagement."
        )

    # Conversion rate recommendations

    if conversion_rate < 2:
        recommendations.append(
            "Low conversion rate: Review landing page design and the customer journey."
        )

    else:
        recommendations.append(
            "Conversion rate is at least 2%. Continue monitoring conversion performance."
        )

    # Display recommendations

    for number, recommendation in enumerate(recommendations, start=1):
        print(f"{number}. {recommendation}")

    print("\nNote: These are indicative rules, not universal industry benchmarks.")
    print("Actual targets should depend on the industry and campaign objectives.")


# ==================================================
# 6. ADD NEW CAMPAIGN
# ==================================================

def add_campaign():

    print("\n========== ADD NEW CAMPAIGN ==========")

    campaign_name = input("Enter campaign name: ").strip()

    if not campaign_name:
        print("Campaign name cannot be empty.")
        return

    advertising_spend = get_number("Enter advertising spend (£): ")
    impressions = get_number("Enter total impressions: ", int)
    clicks = get_number("Enter total clicks: ", int)
    conversions = get_number("Enter total conversions: ", int)
    revenue = get_number("Enter total revenue (£): ")

    # Validate business data

    if advertising_spend <= 0:
        print("Advertising spend must be greater than zero.")
        return

    if impressions <= 0:
        print("Impressions must be greater than zero.")
        return

    if clicks <= 0:
        print("Clicks must be greater than zero.")
        return

    if conversions <= 0:
        print("Conversions must be greater than zero.")
        return

    if clicks > impressions:
        print("Invalid data: clicks cannot exceed impressions.")
        return

    if conversions > clicks:
        print("Invalid data: conversions cannot exceed clicks.")
        return

    # Calculate marketing metrics

    ctr = calculate_ctr(clicks, impressions)
    cpc = calculate_cpc(advertising_spend, clicks)
    conversion_rate = calculate_conversion_rate(conversions, clicks)
    cpa = calculate_cpa(advertising_spend, conversions)
    roas = calculate_roas(revenue, advertising_spend)

    # Prepare campaign information

    campaign_data = {
        "Campaign Name": campaign_name,
        "Advertising Spend": advertising_spend,
        "Impressions": impressions,
        "Clicks": clicks,
        "Conversions": conversions,
        "Revenue": revenue,
        "CTR": round(ctr, 2),
        "CPC": round(cpc, 2),
        "Conversion Rate": round(conversion_rate, 2),
        "CPA": round(cpa, 2),
        "ROAS": round(roas, 2)
    }

    # Display campaign results

    print("\n========== CAMPAIGN RESULTS ==========")

    print("Campaign:", campaign_name)
    print(f"CTR: {ctr:.2f}%")
    print(f"CPC: £{cpc:.2f}")
    print(f"Conversion Rate: {conversion_rate:.2f}%")
    print(f"CPA: £{cpa:.2f}")
    print(f"ROAS: {roas:.2f}x")

    # Save campaign

    save_campaign(campaign_data)

    print("\nCampaign successfully saved!")

    # Generate recommendations

    generate_recommendations(campaign_data)


# ==================================================
# 7. COMPARE SAVED CAMPAIGNS
# ==================================================

def compare_campaigns():

    campaigns = load_campaigns()

    if not campaigns:
        print("\nNo saved campaigns available.")
        return

    print("\n========== CAMPAIGN COMPARISON ==========")

    for campaign in campaigns:

        print("\nCampaign:", campaign["Campaign Name"])
        print("CTR:", campaign["CTR"] + "%")
        print("CPC: £" + campaign["CPC"])
        print("Conversion Rate:", campaign["Conversion Rate"] + "%")
        print("CPA: £" + campaign["CPA"])
        print("ROAS:", campaign["ROAS"] + "x")

    best_campaign = max(
        campaigns,
        key=lambda campaign: float(campaign["ROAS"])
    )

    print("\n========== BEST PERFORMING CAMPAIGN ==========")

    print("Campaign:", best_campaign["Campaign Name"])
    print("ROAS:", best_campaign["ROAS"] + "x")


# ==================================================
# 8. CREATE CAMPAIGN CHART
# ==================================================

def create_campaign_chart():

    campaigns = load_campaigns()

    if not campaigns:
        print("\nNo campaign data available for chart.")
        return

    campaign_names = [
        campaign["Campaign Name"] for campaign in campaigns
    ]

    roas_values = [
        float(campaign["ROAS"]) for campaign in campaigns
    ]

    plt.figure(figsize=(9, 5))

    plt.bar(campaign_names, roas_values)

    plt.title("Marketing Campaign ROAS Comparison")
    plt.xlabel("Campaign Name")
    plt.ylabel("Return on Ad Spend (ROAS)")

    plt.tight_layout()

    plt.savefig("campaign_comparison.png")

    plt.show()

    print("\nChart saved successfully!")


# ==================================================
# 9. MAIN MENU
# ==================================================

def main():

    while True:

        print("\n==========================================")
        print("     MARKETING CAMPAIGN ANALYSER")
        print("==========================================")

        print("\n1. Add a new campaign")
        print("2. Compare saved campaigns")
        print("3. View campaign chart")
        print("4. Exit")

        choice = input("\nSelect an option (1-4): ")

        if choice == "1":
            add_campaign()

        elif choice == "2":
            compare_campaigns()

        elif choice == "3":
            create_campaign_chart()

        elif choice == "4":
            print("\nThank you for using Marketing Campaign Analyser!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3 or 4.")


# ==================================================
# 10. RUN APPLICATION
# ==================================================

if __name__ == "__main__":
    main()


    