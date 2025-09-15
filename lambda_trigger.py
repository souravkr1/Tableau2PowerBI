import boto3, json, os

glue = boto3.client("glue")

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    print(f"New Tableau file uploaded: s3://{bucket}/{key}")

    response = glue.start_job_run(
        JobName=os.environ['GLUE_JOB_NAME'],
        Arguments={
            "--S3_INPUT_PATH": f"s3://{bucket}/{key}",
            "--S3_OUTPUT_PATH": f"s3://{bucket}/parsed/{key}.json"
        }
    )
    return {"statusCode": 200, "body": json.dumps(f"Glue job started: {response['JobRunId']}")}
