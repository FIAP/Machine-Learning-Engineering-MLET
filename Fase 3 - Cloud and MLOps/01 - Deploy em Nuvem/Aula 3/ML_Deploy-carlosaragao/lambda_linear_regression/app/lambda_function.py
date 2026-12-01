import json
import os
import joblib

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "linear_salary_model.joblib")

model = joblib.load(MODEL_PATH)


def lambda_handler(event, context):
    try:
        body = event

        # Caso venha de Function URL ou API Gateway
        if isinstance(event, dict) and "body" in event:
            body = event["body"]
            if isinstance(body, str):
                body = json.loads(body)

        ano = float(body["ano"])
        prediction = float(model.predict([[ano]])[0])

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "ano": ano,
                "salario_mensal_brl": round(prediction, 2)
            })
        }

    except KeyError:
        return {
            "statusCode": 400,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "erro": "O campo 'ano' é obrigatório."
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "erro": str(e)
            })
        }