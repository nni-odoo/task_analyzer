### Provide the Odoo data fetcher template ###

import os
import xmlrpc.client

from dotenv import load_dotenv

load_dotenv()

ODOO_URL = "https://www.odoo.com"
db = "openerp"

def get_credentials() -> int:
    """ Authenticate and return user ID """
    # fetch username and password
    username, password = os.getenv("ODOO_USERNAME"), os.getenv("ODOO_API_KEY")
    assert username and password, "Missing ODOO_USERNAME or ODOO_API_KEY environment variables"

    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(db, username, password, {})
    if not uid:
        raise ValueError("Authentication failed")

    return uid, password

def rpc(model, method, *args, **kwargs):
    """ Generic RPC call to Odoo """
    uid, password = get_credentials()
    models = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/object")
    
    return models.execute_kw(db, uid, password, model, method, list(args), kwargs)

def fetch_tasks(project_ids=[], task_ids=[], **kwargs):
    """ Fetch task information from specific projects and or tasks"""
    assert project_ids or task_ids, "At least one of project_ids or task_ids must be provided"

    fields = ["id", "name", "effective_hours"] 
    domain = []
    if project_ids:
        domain.extend([("project_id", "in", project_ids)])
    if task_ids:
        domain.extend([("id", "in", task_ids)])

    return rpc("project.task", "search_read", domain, fields, **kwargs)
