import boto3
s3 = boto3.resource('s3')

def bucket_list(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)
        
def create_bucket(s3):
    bucket_name = input("Enter the bucket name you want to create: ")
    s3.create_bucket(Bucket=bucket_name,
                     CreateBucketConfiguration={'LocationConstraint': 'ap-south-1'})
    print(f"Bucket {bucket_name} create successfully")
    
def upload_backup_file(s3, file_name, bucket_name, key_name):
    data = open(file_name, 'rb')
    s3.Bucket(bucket_name).put_object(body=data, key=key_name)
    print(f"File {file_name} uploaded to bucket {bucket_name} with key {key_name} successfully")    

def delete_bucket(s3, bucket_name):
    bucket = s3.Bucket(bucket_name)
    bucket.objects.all().delete()
    bucket.delete()
    print(f"Bucket {bucket_name} deleted successfully")

file_name = "/root/python_scripts/backup/backup_2025-10-06.tar.gz"
bucket_name = "testingbucketwithpython"
key_name = "my_backup.tar.gz"

#upload_backup_file(s3, file_name, bucket_name, key_name)    
#create_bucket(s3)
delete_bucket(s3, bucket_name)
#bucket_list(s3)
