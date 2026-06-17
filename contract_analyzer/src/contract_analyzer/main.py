from .crew import ContractAnalyzer


def run():
    sample_contract = """
    SERVICE AGREEMENT

    This Agreement is between ClientCo and Flexidigit. Flexidigit will build and maintain a web
    application for managing customer orders and reports. The service will be available 99.5% of the
    time per month, excluding scheduled maintenance. ClientCo will pay INR 10,00,000 in 3 milestones
    and provide API access to their existing CRM.
    """

    sample_invoice = None  # replace with real invoice JSON later

    app = ContractAnalyzer()
    crew = app.crew()

    result = crew.kickoff(
        inputs={
            "document": sample_contract,
            "invoice": sample_invoice,
        }
    )

    print("=== CREW FINAL OUTPUT ===")
    print(result)


if __name__ == "__main__":
    run()