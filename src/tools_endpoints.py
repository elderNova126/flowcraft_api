import os
import json

from openai import OpenAI

MODEL_TO_USE = "gpt-4-0125-preview"


def GetStartupCosts(startupIdea: str):
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
    )

    assistant_message = "You are an experienced entrepreneur and financial counselor who is giving advice to a first-time entrepreneur. Using financial history and your knowledge, you are calculating the startup costs involved in starting a new business. They are looking for these costs: One time costs and Monthly costs. Under One time costs, include different categories like Legal, Marketing, and Equipment and more. Under Monthly costs, include categories like Rent, Utilities, and Payroll and more. Provide a detailed explanation of each category and the average costs involved in each category. Provide a total estimate of the startup costs involved in starting a new business."

    example_json_response = {
        "one_time_costs": {
            "legal": {
                "description": "Legal fees for setting up the business, including incorporation and trademark registration.",
                "average_cost": "$1,000 - $5,000",
            },
            "marketing": {
                "description": "Marketing costs for promoting the business, including advertising and social media campaigns.",
                "average_cost": "$500 - $5,000",
            },
            "equipment": {
                "description": "Equipment costs for the business, including computers, furniture, and machinery.",
                "average_cost": "$1,000 - $10,000",
            },
        },
        "monthly_costs": {
            "rent": {
                "description": "Monthly rent for the business premises.",
                "average_cost": "$1,000 - $5,000",
            },
            "utilities": {
                "description": "Monthly utility bills for the business, including electricity, water, and internet.",
                "average_cost": "$100 - $500",
            },
            "payroll": {
                "description": "Monthly payroll costs for employees, including salaries and benefits.",
                "average_cost": "$1,000 - $5,000",
            },
        },
        "total_estimate": "$5,600 - $35,000",
    }

    assistant_message_2 = "Here is an example JSON response for the startup costs involved in starting a new business: " + \
        json.dumps(example_json_response) + \
        " Please provide a similar response for the startup costs involved in starting a new business based on the given startup idea."
    
    user_message = f"Given the startup idea: {startupIdea}, what are the startup costs involved in starting a new business?"

    completion = client.chat.completions.create(
        model=MODEL_TO_USE,
        messages=[
            {"role": "system", "content": assistant_message},
            {"role": "system", "content": assistant_message_2},
            {"role": "user", "content": user_message},
        ],
        response_format={"type": "json_object"},
    )

    print(completion.choices[0].message.content)
    startup_costs = json.loads(completion.choices[0].message.content)
    return startup_costs
