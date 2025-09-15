import sys, boto3, xml.etree.ElementTree as ET, json
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ["S3_INPUT_PATH", "S3_OUTPUT_PATH"])
s3_input, s3_output = args["S3_INPUT_PATH"], args["S3_OUTPUT_PATH"]
s3 = boto3.client("s3")

def extract_metadata(xml_content):
    tree = ET.ElementTree(ET.fromstring(xml_content))
    root = tree.getroot()
    connections, calcs = [], []
    for conn in root.findall(".//connection"):
        connections.append({
            "class": conn.attrib.get("class"),
            "server": conn.attrib.get("server"),
            "dbname": conn.attrib.get("dbname"),
            "username": conn.attrib.get("username"),
            "authentication": conn.attrib.get("authentication"),
            "query": conn.attrib.get("query")
        })
    for calc in root.findall(".//calculation"):
        calcs.append({
            "name": calc.attrib.get("column"),
            "formula": calc.attrib.get("formula")
        })
    return {"connections": connections, "calculations": calcs}

bucket, key = s3_input.split("/")[2], "/".join(s3_input.split("/")[3:])
xml = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8")
metadata = extract_metadata(xml)
out_bucket, out_key = s3_output.split("/")[2], "/".join(s3_output.split("/")[3:])
s3.put_object(Bucket=out_bucket, Key=out_key, Body=json.dumps(metadata, indent=2))
print("✅ Extracted metadata saved", s3_output)
