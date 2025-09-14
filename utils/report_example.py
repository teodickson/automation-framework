from utils.qase_client import QaseClient
import os, time
if __name__ == '__main__':
    key = os.getenv('QASE_API_KEY')
    project = os.getenv('QASE_PROJECT')
    if not key or not project:
        print('QASE_API_KEY and QASE_PROJECT not set. Exiting.')
    else:
        q = QaseClient(api_key=key, project=project)
        run = q.create_run(title='Example run from script')
        print('Created run:', run)
