# What is Pydantic?
# Pydantic is a Python library used to validate and manage data using Python type annotations.

# It checks whether incoming data follows the rules we define.

# For example:
# Field	Expected type	Additional rule
# color	String	Cannot be empty

# Pydantic checks whether incoming data follows the rules we define in our application.

# For example, it checks data types, required fields and validation constraints.

from pydantic import BaseModel, Field, ValidationError


class SareeRequest(BaseModel):

    color: str = Field(min_length=1)

    fabric: str = Field(min_length=1)

    occasion: str = Field(min_length=1)

    budget: int = Field(gt=0)


# Valid customer data
customer_data = {
    "color": "red",
    "fabric": "silk",
    "occasion": 1,
    "budget": 5000
}


try:
    request = SareeRequest(**customer_data)

    print("Validation successful!")
    print(request)

except ValidationError as error:
    print("Validation failed!")
    print(error)