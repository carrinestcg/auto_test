import requests
import logging
import urllib3
from DB_connect import DB_execute, DB_query_one
from datetime import datetime, timedelta
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
def update_promotion_setting_time (promotion_id):
    today = datetime.now().strftime("%Y-%m-%d")
    SQL = f"""
    UPDATE TCG_MCSDB.MCS_PROMOTION_SETTING
    SET START_TIME = TO_TIMESTAMP('{today} 00:00:00.000', 'YYYY-MM-DD HH24:MI:SS.FF3')
    WHERE ID = '{promotion_id}'
    """
    return DB_execute(SQL)

def update_promotion_audit_time (promotion_id):
    today = datetime.now().strftime("%Y-%m-%d")
    SQL = f"""
    UPDATE TCG_MCSDB.PROMO_QUEST_DISPATCH_AUDIT_SUMMARY
    SET LAST_PROCESS_TIME = TO_TIMESTAMP('{today} 00:00:00.000', 'YYYY-MM-DD HH24:MI:SS.FF3')
    WHERE PROMOTION_ID = '{promotion_id}'
    """
    return DB_execute(SQL)

def check_promotion_type(promotion_id):
    try:
        pid = int(str(promotion_id).strip())
    except (TypeError, ValueError):
        logging.error("活動 ID 不是數字: %s", promotion_id)
        return None
    SQL = f"""
    SELECT NAME, TYPE
    FROM TCG_MCSDB.MCS_PROMOTION_SETTING
    WHERE ID = {pid}
    """
    row = DB_query_one(SQL)
    if not row:
        return None
    return {
        "name": row.get("NAME"),
        "type": row.get("TYPE"),
    }


def main(PROMOTION_ID, check_type=None):
    if PROMOTION_ID and check_type:
        logging.info(f"查活動資訊 setting_ID: {PROMOTION_ID}")
        info = check_promotion_type(PROMOTION_ID)
        if not info:
            logging.error("查無活動 NAME/TYPE")
            return False, None
        logging.info("活動 NAME=%s TYPE=%s", info.get("name"), info.get("type"))
        return True, info

    if PROMOTION_ID:
        logging.info(f"拿到setting_ID: {PROMOTION_ID}")
        update_promotion_setting_time(PROMOTION_ID)
        update_promotion_audit_time(PROMOTION_ID)
        return True, None

    logging.error("沒有拿到PROMOTION_ID")
    return False, None