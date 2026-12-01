from datetime import datetime
import oracledb
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
def DB_connect(SQL):
    host="10.81.1.11"
    port = 1521              
    service_name = "tcgsit"
    username = "TCG_MCSDB"
    password = "Jv7UrDc7rsqJ87Km"

    dsn=f"{host}:{port}/{service_name}"

    conn=oracledb.connect(
        user=username,
        password=password,
        dsn=dsn
    )
    cursor=conn.cursor()
    cursor.execute(f"{SQL}")
    rows=cursor.fetchall()
    try:
        if rows:
            colums=[]
            for desc in cursor.description:
                colums.append(desc[0])
            for row in rows:
                print("="*60)
                print("資訊")
                print("="*60)
                for col,val in zip(colums,row):
                    if isinstance(val,datetime):
                        val_str=val.strftime('%Y-%m-%d %H:%M:%S')
                    elif val==" ":
                        val_str='(空白)'
                        
                    elif val is None:
                        val_str='NULL'
                        
                    else:
                        val_str=str(val)
                    
                    print(f"{col:25s}: {val_str}")
                    
        else:
            logging.info("查無資料")
            return None
        return str(rows[0][0])
            
    except oracledb.DatabaseError as e:
        logging.error(f"❌ 資料庫錯誤: {e}")
    except Exception as e:
        logging.error(f"❌ 未預期的錯誤: {str(e)}")
    finally:
        if cursor in locals() and cursor:
            cursor.close()
        if conn in locals() and conn:
            conn.close()
            
def DB_query_one(SQL):
    """跑 SELECT，回傳第一列 {欄位: 值}；查無資料回 None。"""
    host = "10.81.1.11"
    port = 1521
    service_name = "tcgsit"
    username = "TCG_MCSDB"
    password = "Jv7UrDc7rsqJ87Km"
    dsn = f"{host}:{port}/{service_name}"

    conn = None
    cursor = None
    try:
        conn = oracledb.connect(user=username, password=password, dsn=dsn)
        cursor = conn.cursor()
        cursor.execute(SQL)
        row = cursor.fetchone()
        if not row:
            logging.info("查無資料")
            return None
        columns = [desc[0] for desc in cursor.description]
        return dict(zip(columns, row))
    except oracledb.DatabaseError as e:
        logging.error(f"❌ 資料庫錯誤: {e}")
        return None
    except Exception as e:
        logging.error(f"❌ 未預期的錯誤: {str(e)}")
        return None
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def DB_execute(SQL):
    host = "10.81.1.11"
    port = 1521
    service_name = "tcgsit"
    username = "TCG_MCSDB"
    password = "Jv7UrDc7rsqJ87Km"
    dsn = f"{host}:{port}/{service_name}"

    conn = None
    cursor = None
    try:
        conn = oracledb.connect(user=username, password=password, dsn=dsn)
        cursor = conn.cursor()
        cursor.execute(SQL)
        conn.commit()
        logging.info("✅ 執行成功")
        return True

    except oracledb.DatabaseError as e:
        logging.error(f"❌ 資料庫錯誤: {e}")
        return False
    except Exception as e:
        logging.error(f"❌ 未預期的錯誤: {str(e)}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def ODSDB_execute(SQL):
    host = "10.81.1.11"
    port = 1521
    service_name = "tcgsit"
    username = "TCG_ODSDB"
    password = "3JAqs3RpSnsw99SF"
    dsn = f"{host}:{port}/{service_name}"

    conn = None
    cursor = None
    try:
        conn = oracledb.connect(user=username, password=password, dsn=dsn)
        cursor = conn.cursor()
        cursor.execute(SQL)
        conn.commit()
        logging.info("✅ 執行成功")
        return True

    except oracledb.DatabaseError as e:
        logging.error(f"❌ 資料庫錯誤: {e}")
        return False
    except Exception as e:
        logging.error(f"❌ 未預期的錯誤: {str(e)}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def PROMODB_execute(SQL):
    host = "10.81.1.11"
    port = 1521
    service_name = "tcgsit"
    username = "TCG_PROMDB"
    password = "Ae2Lr8Gv1Tl5"
    dsn = f"{host}:{port}/{service_name}"

    conn = None
    cursor = None
    try:
        conn = oracledb.connect(user=username, password=password, dsn=dsn)
        cursor = conn.cursor()
        cursor.execute(SQL)
        conn.commit()
        logging.info("✅ 執行成功")
        return True

    except oracledb.DatabaseError as e:
        logging.error(f"❌ 資料庫錯誤: {e}")
        return False
    except Exception as e:
        logging.error(f"❌ 未預期的錯誤: {str(e)}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
        