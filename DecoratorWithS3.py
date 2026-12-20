##  Building s3 decorator 
import functools
import logging
import random
import time
import boto3
from botocore.exceptions import ClientError EndpointConnectionError

logger = logging.getLogger(__name__)

#transient AWS error codes worth retrying
RETRYABLE_ERROR_CODES = {
        "SlowDown",
        "RequestTimeout",
        "InternalError",
        "ServiceUnavailable",
        "500",
        "503"
    }

def retry_s3(max_retries: int =3, base_delay: float =0.5, max_delay: float = 10.0):
    """
    Decorator that retries s3 operations using exponential backoff with full Jitter
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_retries+1):
                try:
                    return func(*args, **kwargs)
                
                except EndpointConnectionError as e:
                    
                    #Network-Level failure: always transient
                    if attempt == max_retries:
                        logger.error(f"s3 connection failed after {max_retries} attempt.")
                        raise
                    
                    error_code= "EndpointConnectionError"
                    
                except ClientError as e:
                    error_code = e.response.get("Error", {}).get("Code", "")
                    raise
                           
            
            #Exponential backoff + Full Jitter to prevent thundering herd
            exp_backoff = min(max_delay,, base_delay * (2** (attempt -1)))
            sleep_time  = random.uniform(0, exp_backoff)
            
            
            logger.warning(
                f"s3 call '{func.__name__}' failed with {error_code} "
                f"(attempt {attempt}/{max_retries}). Retrying in {sleep_time:.2f}s.."
            )
            time.sleep(sleep_time)
            
        return wrapper
    return decorator
            
 
 
 s3_client = boto3.client("s3")
 
 @retry_s3(max_retries=4, base_delay=0.5)
 def upload_payload(bucket: str , key: str, data: bytes): 
     return s3_client.put_object(Bucket=bucket, key=key, Body=data)
