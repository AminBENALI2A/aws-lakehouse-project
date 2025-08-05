import boto3
import json

def lambda_handler(event, context):
    glue = boto3.client('glue')
    
    # Optional: print event for debugging
    print("Event:", json.dumps(event))
    
    job_name = 'JobScript'  # replace with your actual job name
    print("hello")

    #response = glue.start_job_run(JobName=job_name)
    
    #print("Glue Job Started:", response['JobRunId'])
    #return {
    #    'statusCode': 200,
    #    'body': json.dumps('Glue Job triggered successfully!')
    #}
