import sys, boto3, json
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ["S3_INPUT_PATH", "S3_M_OUTPUT", "S3_DAX_OUTPUT"])
s3_input, s3_m, s3_dax = args["S3_INPUT_PATH"], args["S3_M_OUTPUT"], args["S3_DAX_OUTPUT"]
s3 = boto3.client("s3")
bedrock = boto3.client("bedrock-runtime")

bucket, key = s3_input.split("/")[2], "/".join(s3_input.split("/")[3:])
metadata = json.loads(s3.get_object(Bucket=bucket, Key=key)["Body"].read())

def translate_to_powerbi(calc):
    prompt = f"Convert Tableau calc to Power BI (M+DAX). Handle LOD and table calcs.

Tableau: {calc}"
    resp = bedrock.invoke_model(modelId="anthropic.claude-v2", body=json.dumps({"prompt": prompt, "max_tokens":500}))
    text = json.loads(resp["body"].read().decode())["completion"]
    return text

m_queries, dax_stubs = [], []
for c in metadata["calculations"]:
    translation = translate_to_powerbi(c["formula"])
    m_queries.append({"name": c["name"], "m_query": f"let {c['name']} = ... in {c['name']}"})
    dax_stubs.append({"name": c["name"], "dax": translation})

s3.put_object(Bucket=bucket, Key=s3_m.split("/", 3)[-1], Body=json.dumps(m_queries, indent=2))
s3.put_object(Bucket=bucket, Key=s3_dax.split("/", 3)[-1], Body=json.dumps(dax_stubs, indent=2))
print("✅ Generated M + DAX stubs saved.")
