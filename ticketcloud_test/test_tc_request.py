import requests
import logging


log = logging.getLogger(__name__)


try:
    resp = requests.get(
            url='https://ticketscloud.com/v1/widgets/common?event=6b16c94be88a7b6c94ea1d37&token=eyJhbGciOiJIUzI1NiIsImlzcyI6InRpY2tldHNjbG91ZC5ydSIsInR5cCI6IkpXVCJ9.eyJwIjoiNmE3MzcyYmMyOTJjMzkwMzBhMTg0YzA3In0.sSSlkW9byYbbNSHqMylrOiEcco4UiveyHuiDLavBUYs',
            verify=False)
    print(resp.status_code)
    print(resp.json())
except Exception as e:
    log.error('error %s', e, exc_info=True)
