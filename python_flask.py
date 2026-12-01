from flask import Flask, render_template, request, jsonify, Response, json
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")
import MANUAL_SINGLE
import MANUAL_BATCH
import PROMOCODE_BATCH
import FRONTEND_DEPOSIT
import MANUAL_SIGN
import NEW_REGISTER_API
import Customer_id
import auto_create_ticket
import Manual_create_single_with_confirm
import SameTimeLogin_manager
import PLAYER_RANK
import Condition_create_bonus
import ALL_deposit_promotion
import Create_all_promotion
import Frontend_receive_reward
import Frontend_receive_ticket
import App_download_API
import Change_password
import Lott_bet_without_main
import Compensation_api
import PostCard_Code
import test_manual_bonus
import pytest
from Create_member_Account import async_create_main
from deposit_api import batch_approve
import pandas as pd
import logging
import threading
import asyncio
import subprocess
import sys
import Extra_Reward
import test_Extra_bonus
import Acheivement_bonus
import schedule_manual
import create_qa_task
import create_bug
import qa_jira_fill
import calculate_workdays
from Verify_Info import verify_info
from version_util import load_version_info
import SameTimeReceiveTicket
import Backend_Deposit
import create_free_spin_event
import DEPOSIT_DATA
import update_schedule_task
import rescue_reward_api
import edit_prmotion_time_and_checkInfo
import jira_daily_reminder


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
python_flask=Flask(__name__)


@python_flask.route("/")
def hello():
    return render_template("index.html", version_info=load_version_info())


@python_flask.route("/api/version")
def api_version():
    return jsonify(load_version_info())
def auto_create_member_player(platform_type,username,amount, invite_key="", invite_value=""):
        for platform in platform_type:
            if platform in ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                try:
                    result =asyncio.run(async_create_main(platform,username,amount, invite_key, invite_value))
                    if isinstance(result, tuple) and len(result) == 2:
                        return result
                    else:
                        return 0,None
                except Exception as e:
                    logging.error(f"創建玩家 {username} 發生錯誤: {e}")
                    return 0,None
        return 0, None
def auto_create_player(platform_type,username_list):
        for platform in platform_type:
            if platform in ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                try:
                    result = NEW_REGISTER_API.main(platform, username_list)
                    if isinstance(result, dict):
                        return result
                    if isinstance(result, tuple) and len(result) == 2:
                        result_code, customer_id = result
                        return {
                            "result_code": result_code or 0,
                            "customer_id": customer_id,
                            "message": "Create player Failed" if not result_code else "Create player Successfully",
                            "details": [],
                        }
                    return {
                        "result_code": 0,
                        "customer_id": None,
                        "message": "創建玩家失敗",
                        "details": [],
                    }
                except Exception as e:
                    logging.error(f"創建玩家 {username_list} 發生錯誤: {e}")
                    return {
                        "result_code": 0,
                        "customer_id": None,
                        "message": f"創建玩家發生錯誤: {e}",
                        "details": [],
                    }
        return {
            "result_code": 0,
            "customer_id": None,
            "message": "不支援的平台",
            "details": [],
        }

def batch_approve_func(deposit_platform_type, requestType=None):
        for platform in deposit_platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                batch_approve(platform, requestType=requestType)

def manual_create_bonus(username,platform_type,promotion,ticket_id,amount):
        print(platform_type)
        for platform in platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                return Manual_create_single_with_confirm.main(username, promotion, platform, amount, ticket_id)
        return {"success": False, "code": "PLATFORM_NOT_SUPPORTED", "message": "不支援的平台", "promoType": None}

def auto_create_ticket_func(ticket_type,ticket_input,platform_type):
    for platform in platform_type:
        if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
            for ticket in ticket_type:
                if ticket in ['CASH','FREE_SPIN','TEMU']:

                    ticket_name=f"{ticket_input}_{ticket}"
                    localizations = [
                            {
                                "language": "CN",
                                "name": ticket_name,
                                "description": None,
                                "lossMessage": None,
                                "imageUrl": None,
                                "imageName": None
                            }
                        ]
                    auto_create_ticket.main(ticket,localizations,platform)
                elif ticket in ['RAFFLE','GOLDEN_EGG' ,'WHEEL','GIFT']:
                    ticket_name=f"{ticket_input}_{ticket}"
                    localizations = [
                            {
                                "language": "CN",
                                "name": ticket_name,
                                "description": None,
                                "lossMessage": "loss",
                                "imageUrl": None,
                                "imageName": None
                            }
                        ]
                    auto_create_ticket.main(ticket,localizations,platform)

def frontend_receive_reward(username,platform_type):
        print(platform_type)
        for platform in platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                Frontend_receive_reward.main(username,platform)

def frontend_receive_ticket(username,platform_type):
        print(platform_type)
        for platform in platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                result = Frontend_receive_ticket.main(username,platform)
                return result

def get_customer_data(username,platform_type, Type):
        print(platform_type)
        for platform in platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                customer_detail=Customer_id.main(username,platform, Type)
                return customer_detail
        return None,None,None
        
def trigger_APP_download_API(platform_type,username):
        print(platform_type)
        for platform in platform_type:
            if platform in  ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                result=App_download_API.app_download_main(platform,username)
                return result
isSuccess = False
def trigger_change_password_API(username,platform_type):
        print(platform_type)
        for platform in platform_type:
            if platform in ('gi8viet','huamei','tcgdemov3','rollbet','lodibet','jkscus1','meilin'):
                isSuccess=Change_password.main(username,platform)
        return isSuccess
 
def lottery_bet(username,amount):
        result = Lott_bet_without_main.implement(username,amount)
        return result
        
@python_flask.route('/api/PROMOCODE_BATCH',methods=['POST']) #優惠碼API
def api_PROMOCODE_BATCH():
    data=request.json
    username=data["username"]
    promoCode=data.get("promoCode")
    result =PROMOCODE_BATCH.main(username, promoCode)
    if result :
        return jsonify(
            {
                "success": True,
                "message": "Success Received PromoCode",
                "promoCode": promoCode
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Receive PromoCode Failed",
                "promoCode": promoCode
                }
            ),400
@python_flask.route('/api/SameTimeLogin',methods=['POST']) #並行API
def api_SameTimeLogin():
    isSuccess=SameTimeLogin_manager.main()
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "SameTimeLogin Success"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "SameTimeLogin Failed"
                }
            ),400
@python_flask.route('/api/PLAYER_RANK',methods=['POST']) #升級獎勵API
def api_PLAYER_RANK():
    data=request.json
    username=data["username"]
    isSuccess=PLAYER_RANK.main(username)
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Success Received PromoCode"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Receive PromoCode Failed"
                }
            ),400
@python_flask.route('/api/Codition_create_bonus',methods=['POST']) #條件派發 API
def api_Codition_create_bonus():
    data = request.get_json(silent=True) or {}
    platforms = data.get("platforms") or ["gi8viet"]
    merchant = platforms[0] if isinstance(platforms, list) and platforms else "gi8viet"
    raw_tid = data.get("ticket_id") or data.get("ticketId")
    if raw_tid is None or (isinstance(raw_tid, str) and not raw_tid.strip()):
        return jsonify(
            {"success": False, "message": "ticket_id is required (票券 ID)"}
        ), 400
    isSuccess = Condition_create_bonus.main(merchant, raw_tid)
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Success Received PromoCode"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Receive PromoCode Failed"
                }
            ),400

@python_flask.route('/api/APP_Download',methods=['POST']) #APP下載獎勵API
def api_app_download():
    data=request.get_json(silent=True)
    if not data:
        return jsonify(
        {
            "success": False,
            "message": "Trigger API Failed"
            }
        ),400
        
    username=data["username"]
    platforms=data["platforms"]  
    result=trigger_APP_download_API(platforms,username)
    if result:
        return jsonify(
            {
                "success": True,
                "message": "Trigger API Successfully"
                }
            )
    else:
        return jsonify(
            {
                "success": False,
                "message": "Trigger API Successfully but restrict"
                }
            )
@python_flask.route('/api/Activity_bonus',methods=['POST']) #活躍度獎勵API   
@python_flask.route('/api/QUEST_bonus',methods=['POST']) #任務獎勵API    
@python_flask.route('/api/Achievement_bonus',methods=['POST']) #成就獎勵API
def api_Achievement_bonus():
    data=request.get_json(silent=True)
    if not data:
        return jsonify(
        {
            "success": False,
            "message": "Trigger API Failed"
            }
        ),400

    platforms=data.get("platforms") or ["gi8viet"]
    username=data.get("username", "").strip()
    if not username:
        return jsonify({"success": False, "message": "請填寫玩家帳號"}), 400

    customer_id=Customer_id.main(username, platforms, 1)
    if not customer_id:
        return jsonify({"success": False, "message": f"查無玩家 Customer ID：{username}"}), 400

    promoType = data.get("type")
    promotion_id = data.get("promotion_id")
    logging.info(f"promoType: {promoType}, type: {type(promoType)}")
    logging.info(f"CustomerId: {customer_id}, promotionId: {promotion_id}")
    result = Acheivement_bonus.main(customer_id, promoType, promotion_id)
    if not isinstance(result, (tuple, list)) or len(result) != 3:
        logging.error("Acheivement_bonus.main 回傳格式異常: %s", result)
        return jsonify({"success": False, "message": "Trigger API Failed"}), 500
    claimedMoney, claimedPoint, claimedTickets = result
    if claimedMoney is not None or claimedPoint is not None or claimedTickets is not None:
        return jsonify(
            {
                "success": True,
                "message": "Trigger API Successfully",
                "claimedMoney": claimedMoney,
                "claimedPoint": claimedPoint,
                "claimedTickets": claimedTickets
                }
            )
    else:
        return jsonify(
            {
                "success": False,
                "message": "Trigger API Failed"
                }
            )
    
@python_flask.route('/api/Compensation_api',methods=['POST']) #幸運注單補派獎API
def api_Compensation():
    data=request.get_json(silent=True)
    round_id=data["round_id"]
    isSuccess=Compensation_api.main(round_id)
    
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Compensation Success"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Compensation Failed"
                }
            ),500
        
@python_flask.route('/api/Schedule_manual_bonus',methods=['POST']) #定時任務API
def api_schedule_manual_bonus():
    data=request.get_json(silent=True)
    setting_id=data["promotion_id"]
    date=data["date"]
    isSuccess=schedule_manual.main(setting_id, date)

    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Schedule Manual Bonus Success"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Schedule Manual Bonus Failed"
                }
            ),500
@python_flask.route('/api/Rescue_Reward_api',methods=['POST']) #救援金API
def api_Resue_reward_bonus():
    data=request.get_json(silent=True)
    platforms=data["platforms"]
    date=data["date"]
    isSuccess=rescue_reward_api.main(platforms, date)

    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Resuce reward api Success"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Resuce reward api Failed"
                }
            ),500
    
@python_flask.route('/api/Check_Promotion_Info', methods=['POST'])  # 查看活動 NAME / TYPE
def api_Check_Promotion_Info():
    data = request.get_json(silent=True) or {}
    promotion_id = data.get("promotion_id")
    is_success, info = edit_prmotion_time_and_checkInfo.main(promotion_id, check_type=True)
    if is_success and info:
        name = info.get("name") or "—"
        promo_type = info.get("type")
        promo_type = "—" if promo_type is None else str(promo_type)
        return jsonify(
            {
                "success": True,
                "kind": "check_promotion_info",
                "message": f"{name}（type {promo_type}）",
                "data": {
                    "promotion_id": promotion_id,
                    "name": name,
                    "type": promo_type,
                },
            }
        ), 200
    return jsonify(
        {
            "success": False,
            "kind": "check_promotion_info",
            "message": "查無活動資訊，請確認活動 ID",
        }
    ), 404


@python_flask.route('/api/Edit_Promotion_Time', methods=['POST'])  # 更改任務開始時間
def api_Edit_Promotion_Time():
    data = request.get_json(silent=True) or {}
    promotion_id = data.get("promotion_id")
    is_success, _ = edit_prmotion_time_and_checkInfo.main(promotion_id)

    if is_success:
        return jsonify(
            {
                "success": True,
                "message": "Edit promotionTime Success",
            }
        ), 200
    return jsonify(
        {
            "success": False,
            "message": "Edit promotionTime Failed",
        }
    ), 500

@python_flask.route('/api/PostCard_api',methods=['POST']) #郵寄碼API
def api_PostCard_Code():
    data=request.get_json(silent=True)
    username=data["username"]
    platforms=data["platforms"]
    requireType=data.get("requireType", "N")
    isSuccess, postcardCode = PostCard_Code.main(username, platforms, requireType)
    
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": f"郵寄碼領取成功：{postcardCode}",
                "postcardCode": postcardCode,
                "requireType": requireType,
                }
            ),200
    else:
        fail_message = "郵寄碼領取失敗"
        if postcardCode:
            fail_message = f"{fail_message}：{postcardCode}"
        return jsonify(
            {
                "success": False,
                "message": fail_message,
                "postcardCode": postcardCode,
                "requireType": requireType,
                }
            ),500
        
@python_flask.route('/api/Extra_Reward_api',methods=['POST']) #翻倍獎勵API
def api_Extra_Reward():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "message": "Missing request body"}), 400
    username=data["username"]
    ticket_id_list = data.get("ticket_id_list", [])
    ticketQuantity=data["amount"]
    promotion_id=data["promotion_id"]
    amount=data["deposit-amount-id"]
    Extra_Promo_ID=data["extra_promo_id"]
    isSuccess=Extra_Reward.main(username, ticket_id_list, ticketQuantity, promotion_id, amount, Extra_Promo_ID)
    
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Extra Reward receive Success"
                }
            ),200
    else:
        return jsonify(
            {
                "success": False,
                "message": "Extra Reward receive Failed"
                }
            ),500
@python_flask.route('/api/Change_password',methods=['POST']) #變更密碼API
def api_Change_password():
    data=request.json
    username=data["username"]
    platforms=data["platforms"] 
    isSuccess=trigger_change_password_API(username,platforms)
    if isSuccess:
        return jsonify(
            {
                "success": True,
                "message": "Change password Successfully"
                }
            )
    else:
        return jsonify(
            {
                "success": False,
                "message": "Change password Failed"
                }
            )
        
@python_flask.route('/api/Single_Manual_create',methods=['POST']) #回歸測試 創建個人
def api_manual_create_single():
    
    result = subprocess.run(
    [sys.executable, "-m", "pytest", "test_manual_bonus.py::TestSingleBonus", "-v"],
    cwd="/Users/user/Documents/GitHub/auto_test",
    capture_output=True,
    text=True
    )   
    return {
    "success": result.returncode == 0,
    "summary": result.stdout.split("short test summary info")[-1]
    }
    
@python_flask.route('/api/Input_User_Info', methods=['POST'])
def api_input_user_info():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    platforms = data.get("platforms")
    newUpline = data.get("newUpline", "").strip()

    require_types_raw = data.get("requireTypes")
    if require_types_raw is None:
        require_types_raw = [data.get("requireType", data.get("type", 1))]
    if not isinstance(require_types_raw, (list, tuple)):
        require_types_raw = [require_types_raw]

    require_types = []
    for item in require_types_raw:
        try:
            require_types.append(int(item))
        except (TypeError, ValueError):
            continue

    if not require_types:
        return jsonify({"success": False, "message": "Invalid requireType"}), 400

    verify_labels = {
        1: "手機號",
        2: "身分證",
        3: "名稱",
        4: "WeChat",
        5: "Line ID",
        6: "Apple ID",
        7: "地址",
        8: "Twitter",
        9: "Viber",
        10: "Telegram",
        11: "虛擬錢包",
        12: "WhatsAppId",
        13: "Facebook ID",
        14: "Upline",
        15: "Zalo ID",
        16: "生日",
        17: "銀行卡號"
    }
    value_fields = {
        1: "mobileNumber",
        2: "IDNumber",
        3: "name",
        4: "wechatNumber",
        5: "lineNumber",
        6: "appleIDNumber",
        7: "address",
        8: "twitterID",
        9: "viberID",
        10: "telegramID",
        11: "virtualWalletID",
        12: "whatsappID",
        13: "facebookID",
        14: "upline",
        15: "zaloID",
        16: "birthday",
        17: "bankCardNumber"
    }

    results = []
    for require_type in require_types:
        if require_type not in verify_labels:
            results.append({
                "requireType": require_type,
                "verifyType": require_type,
                "success": False,
                "message": "Unknown requireType",
            })
            continue

        if require_type == 14 and not newUpline:
            results.append({
                "requireType": require_type,
                "verifyType": require_type,
                "success": False,
                "message": "Verify Upline Failed: newUpline is required",
                **{field: None for field in value_fields.values()},
                "upline": None,
            })
            continue

        result, value = verify_info(username, platforms, require_type, newUpline)
        if value is not None and require_type in (1, 2, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17):
            value = str(value)
        elif value is not None:
            value = str(value)

        label = verify_labels[require_type]
        item = {
            "requireType": require_type,
            "verifyType": require_type,
            "success": bool(result),
            "message": f"Verify {label} {'Successfully' if result else 'Failed'}",
        }
        for field_key in value_fields.values():
            item[field_key] = None
        item[value_fields[require_type]] = value
        results.append(item)

    success_count = sum(1 for item in results if item.get("success"))
    overall_success = success_count == len(results) and len(results) > 0

    if len(results) == 1:
        single = results[0]
        response = {
            "success": single["success"],
            "message": single["message"],
            "requireType": single["requireType"],
            "verifyType": single["requireType"],
            "results": results,
        }
        for field_key in value_fields.values():
            response[field_key] = single.get(field_key)
        return jsonify(response)

    response = {
        "success": overall_success,
        "message": f"共 {len(results)} 項：成功 {success_count} 項，失敗 {len(results) - success_count} 項",
        "requireTypes": require_types,
        "results": results,
    }
    return jsonify(response)
    
@python_flask.route('/api/test_Extra_bonus',methods=['POST']) #回歸測試 翻倍獎勵
def api_test_Extra_bonus():
    
    result = subprocess.run(
    [sys.executable, "-m", "pytest", "test_Extra_bonus.py::TestExtraBonus", "-v"],
    cwd="/Users/user/Documents/GitHub/auto_test",
    capture_output=True,
    text=True
    )   
    return {
    "success": result.returncode == 0,
    "summary": result.stdout.split("short test summary info")[-1]
    }
    
@python_flask.route('/api/TICKET_BATCH',methods=['POST']) #前台領取票券API
def api_frontend_receive_ticket():
    data=request.json
    username=data["username"]
    platforms=data["platforms"]  
    frontend_receive_ticket(username,platforms)
    
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )
    
@python_flask.route('/api/BONUS_BATCH',methods=['POST']) #前台領取獎勵API
def api_frontend_receive_reward():
    data=request.json
    username=data["username"]
    platforms=data["platforms"]  
    frontend_receive_reward(username,platforms)
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )

@python_flask.route('/api/LOTTERY_BET',methods=['POST']) #前台彩票投注API
def api_lottery_bet():
    data=request.json
    username=data["username"]
    amount=data["amount"]
    result = lottery_bet(username,amount)
    print(result)
    if result:
        return jsonify(
            {
                "success": True,
                "message": "Trigger API Successfully"
                }
            )
    else:
        return jsonify(
            {
                "success": False,
                "message": "Trigger API Failed"
                }
            )
@python_flask.route('/api/FIXED_DEPOSIT',methods=['POST'])#快捷充值API
@python_flask.route('/api/FRONTEND_DEPOSIT',methods=['POST']) #前台充值API
@python_flask.route('/api/BACKEND_DEPOSIT',methods=['POST']) #後台充值API
def api_Deposit():
    data=request.json
    username_raw = data.get("username", "")
    username_list = [u.strip() for u in username_raw.split(",") if u.strip()]
    amount = data.get("deposit_amount") or data.get("amount")
    platforms = data.get("merchantCode") or []
    verify_type = data.get("type")
    if verify_type == 1:
        result = FRONTEND_DEPOSIT.main(username_list, amount, verify_type)
        label = "充值送"
    elif verify_type == 2:
        result = FRONTEND_DEPOSIT.main(username_list, amount, verify_type)
        label = "快捷充值送"
    elif verify_type == 3:
        ticket_id = data.get("ticket_id")
        if not ticket_id:
            return jsonify({"success": False, "message": "type=3 請提供 ticket_id（充值折抵券 ID）"}), 400
        discount_amount = data.get("discountAmount") or data.get("discount_amount") or 100
        promotion_id = data.get("promotion_id") or None
        if promotion_id == "":
            promotion_id = None
        deposit_amount_promo = data.get("depositAmount")
        if deposit_amount_promo == "":
            deposit_amount_promo = None
        try:
            ticket_id_val = int(ticket_id)
        except (TypeError, ValueError):
            ticket_id_val = ticket_id
        try:
            discount_val = int(discount_amount)
        except (TypeError, ValueError):
            discount_val = discount_amount
        result = FRONTEND_DEPOSIT.main(
            username_list,
            amount,
            verify_type,
            ticket_id=ticket_id_val,
            promotion_id=promotion_id,
            discountAmount=discount_val,
            depositAmount=deposit_amount_promo,
        )
        label = "充值折抵券"
    elif verify_type == 4:
            result = Backend_Deposit.main_batch(username_list, platforms ,amount)
            label = "後台充值"
    else:
        return jsonify({"success": False, "message": f"Unknown type: {verify_type}"}), 400

    return jsonify({
        "success": bool(result),
        "message": f"Trigger {label} {'Successfully' if result else 'Failed'}",
    })

@python_flask.route('/api/MANUAL_SIGN',methods=['POST']) #手工報名活動API
def api_Manual_Sign():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    promotion_id = (data.get("promotion_id") or "").strip()
    requireType=data.get("requireType", "B") 
    password = (data.get("password") or "").strip() or "123qwe"

    if not username:
        return jsonify({"success": False, "message": "請提供 username"}), 400
    if not promotion_id:
        return jsonify({"success": False, "message": "請提供 promotion_id（活動 ID）"}), 400
    if not requireType:
        return jsonify({"success": False, "message": "請提供 requireType"}), 400

    result = MANUAL_SIGN.main(
        username,
        promotion_id,
        requireType,
        password=password,
    )
    if isinstance(result, dict):
        if result.get("success"):
            return jsonify({"success": True, "message": result.get("message", "Trigger API Successfully")}), 200
        return jsonify({"success": False, "message": result.get("message", "Trigger API Failed"), "data": result}), 200

    if result:
        return jsonify(
            {
                "success": True,
                "message": "Trigger API Successfully"
                }
            )
    else:
        return jsonify(
            {
                "success": False,
                "message": "Trigger API Failed"
                }
            )
@python_flask.route('/api/get_customer_data',methods=['POST']) #查詢玩家資訊API
def api_get_customer_data():
    data=request.json
    username=data["username"]
    platforms=data["platforms"]  
    get_customer_data(username,platforms)
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )
@python_flask.route('/api/auto_create_ticket',methods=['POST']) #創建票券API
def api_auto_create_ticket_func():
    data=request.json
    ticket_type=data.get("ticket_type",[]) 
    ticket_input=data.get("ticket_input","")
    platforms=data["platforms"]  
    auto_create_ticket_func(ticket_type,ticket_input,platforms)
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )
    
@python_flask.route('/api/SameTime_ReceiveTicket',methods=['POST']) #同時領取同張票券API
def SameTimeReceiveTicket_api():
    data = request.get_json(silent=True) or {}
    username1 = data.get("username")
    username2 = data.get("username2")
    if not username1 or not username2:
        return jsonify({
            "success": False,
            "message": "請填寫兩個玩家帳號",
        })
    try:
        payload = SameTimeReceiveTicket.main(username1, username2)
        if not payload:
            return jsonify({
                "success": False,
                "message": "同時領取沒有回傳結果",
            })
        return jsonify(payload)
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e),
        }), 500
    
@python_flask.route('/api/MANUAL_CREATE_SINGLE_CONFIRM',methods=['POST']) #手動紅利派發API
def api_manual_create_bonus():
    data = request.get_json(silent=True) or {}
    promotion_id=data["promotion_id"]
    username = (data.get("username") or "").strip()
    if not username:
        return jsonify({"success": False, "code": "INVALID_PARAM", "message": "請填寫玩家帳號"}), 400
    platforms = data.get("platforms") or ["gi8viet"] 
    amount=data["amount"]
    ticket_id=data["ticket_id_list"] #改成list
    result = manual_create_bonus(username, platforms, promotion_id, ticket_id, amount)
    if not isinstance(result, dict):
        logging.error("manual_create_bonus 回傳格式異常: %s", result)
        return jsonify({"success": False, "code": "UNKNOWN_ERROR",
                        "message": "內部回傳格式異常", "promoType": None}), 500
    if result["success"]:
        return jsonify({
            "success": True,
            "code": "OK",
            "message": "Trigger API Successfully",
            "promoType": result.get("promoType"),
        }), 200
        
    return jsonify({
        "success": False,
        "code": result["code"],
        "message": result["message"],
        "promoType": result.get("promoType"),
    }), 400
        
        
@python_flask.route('/api/MANUAL_BATCH',methods=['POST']) #手動紅利派發API
def api_manual_batch():
    data=request.json
    MANUAL_BATCH.main()
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )
   
@python_flask.route('/api/DEPOSIT_API',methods=['POST']) #品牌管理員自動審核API
def api_batch_approve_func():
    data=request.json
    platforms=data["platforms"]  
    requestType=data.get("requestType")
    batch_approve_func(platforms, requestType=requestType)
    
    return jsonify(
        {
            "success": True,
            "message": "Trigger API Successfully"
            }
        )
@python_flask.route('/api/auto_create_player',methods=['POST']) #創建代理玩家API
def api_auto_create_player():
    data = request.get_json(silent=True) or {}
    platforms = data.get("platforms") or []
    username_raw = data.get("username", "")
    username_list = [u.strip() for u in str(username_raw).split(",") if u.strip()]

    if not username_list:
        return jsonify({"success": False, "message": "請提供玩家帳號（username）"}), 400

    result = auto_create_player(platforms, username_list)
    result_code = result.get("result_code", 0)
    customer_id = result.get("customer_id")
    details = result.get("details") or []
    message = result.get("message") or "Create player Failed"

    if result_code in (1, 2):
        success = True
    else:
        success = False

    status_code = 200 if success or result_code == -1 else 400
    return jsonify(
        {
            "success": success,
            "message": message,
            "data": {
                "customer_id": customer_id,
                "details": details,
            }
        }
    ), status_code
@python_flask.route('/api/create_member_player',methods=['POST']) #新建會員玩家
def  auto_create_member_account():
    
        data=request.json
        username=data["username"]
        amount=data["amount"]
        platforms=data["platforms"]
        invite_key = str(data.get("invite_key") or "").strip()
        invite_value = str(data.get("invite_value") or "").strip()
        t=threading.Thread(
            target=auto_create_member_player,
            args=(platforms,username,amount, invite_key, invite_value),
            daemon=True
        )
        t.start()
        return jsonify(
            {
                "success": True,
                "message": "Async create player & wallet triggered"
            }
        )
    
        
@python_flask.route('/api/Customer_name',methods=['POST']) #查看玩家帳號 API
@python_flask.route('/api/Customer_id',methods=['POST']) #查看玩家ID API
def api_check_player_detail():
    try:
        data=request.json
        username=data["username"]
        platforms=data["platforms"]
        Type = data.get("type") 
        customer_id=Customer_id.main(username, platforms, Type)
        if customer_id:
            return jsonify(
                {
                    "success": True,
                    "message": "Trigger API Successfully",
                    "type": Type,
                    "data": {
                        "customer_id":customer_id
                        }
                    }
                )
        else:
            return jsonify(
                {
                    "success": False,
                    "message": "Not receive customer_id",
                    "type": Type,
                    "data": {
                        "customer_id":customer_id
                        }
                    }
                )
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

PROMO_TYPE_MAP = {
    "Deposit": 1,
    "Raffle": 2,
    "Lucky_bet": 3,
    "NEW_Register": 4,
    "Register": 5,
    "App_Download": 6,
    "regiser_mission": 7,
    "rescue": 8,
    "promo_code": 9,
    "mission": 10,
    "manual_bonus": 11,
    "manual_sign": 12,
    "UPGRADE_BONUS": 13,
    "Sign_in_task_choice": 14,
    "VIP_BONUS": 15,
    "login_task": 16,
    "sign_week": 17,
    "sign_new": 18,
    "sign_month": 19,
    "ALL": 20,
}
@python_flask.route("/api/Create_all_promotion", methods=["POST"])
def api_auto_create_promotion():
    data = request.get_json(silent=True) or {}
    platforms = data.get("platforms") or ["gi8viet"]
    merchant_code = platforms[0] if platforms else "gi8viet"
    promotion_types = data.get("promotion_types", [])

    if not promotion_types:
        return jsonify({"success": False, "message": "promotion_types 不能為空"})

    results = []
    for promo_str in promotion_types:
        prom_type = PROMO_TYPE_MAP.get(promo_str)
        if prom_type is None:
            results.append(f"{promo_str}: 未知類型")
            continue
        try:
            Create_all_promotion.create_promotion(prom_type, merchant_code)
            results.append(f"{promo_str}: 成功")
        except Exception as e:
            logging.error(f"create_promotion {promo_str} 失敗: {e}")
            results.append(f"{promo_str}: 失敗 {e}")

    return jsonify({
        "success": True,
        "message": results,
        "merchantCode": merchant_code,
    })


@python_flask.route("/api/ALL_deposit_promotion", methods=["POST"])
def api_all_deposit_promotion():
    """對應前端「達成存款活動」：ALL_deposit_promotion.main(usernames, password)。"""
    data = request.get_json(silent=True) or {}
    usernames = data.get("usernames")
    password = (data.get("password") or "123qwe").strip() or "123qwe"
    username = (data.get("username") or "").strip()
    if not usernames or len(usernames) < 2:
        usernames = [username, username] if username else ["", ""]
    if len(usernames) < 2 or not (usernames[0] and usernames[1]):
        return jsonify(
            {"success": False, "message": "需要玩家帳號（主帳號）；第二帳無欄位時會重複主帳號"}
        ), 400

    def _run():
        try:
            ALL_deposit_promotion.main(usernames, password)
        except Exception as e:
            logging.error("ALL_deposit_promotion: %s", e)

    threading.Thread(target=_run, daemon=True).start()
    return jsonify(
        {
            "success": True,
            "message": "ALL_deposit_promotion started (async)",
        }
    )


@python_flask.route("/api/MANUAL_SINGLE", methods=["POST"])
def api_manual_single():
    MANUAL_SINGLE.main()
    return jsonify({"success": True, "message": "Trigger API Successfully"})

@python_flask.route("/api/UPDATE_SCHEDULE_TASK", methods=["POST"])
def api_update_schedule_task():
    data = request.get_json(silent=True) or {}
    platforms = data.get("platforms") or ["gi8viet"]
    merchant_code = ((platforms[0] if platforms else None) or data.get("merchant_code") or "").strip()
    if not merchant_code:
        return jsonify({"success": False, "message": "請提供平台"}), 400
    result=update_schedule_task.main(merchant_code)
    if result:
        return jsonify({"success": True, "message": "Trigger API Successfully"})
    else:
        return jsonify({"success": False, "message": "Trigger API Failed"}), 500
    
def _merchant_code_from_request(data):
    platforms = data.get("platforms") or []
    if isinstance(platforms, str):
        platforms = [platforms]
    return ((platforms[0] if platforms else None) or data.get("merchant_code") or "").strip()


@python_flask.route("/api/Deposit_data", methods=["POST"])
def api_deposit_data():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    merchant_code = _merchant_code_from_request(data)

    if not username or not merchant_code:
        return jsonify({"success": False, "message": "請提供玩家帳號與平台"}), 400

    row = DEPOSIT_DATA.get_odsdb_data(username, merchant_code)
    if not row:
        return jsonify({"success": False, "message": "查無存款統計"}), 404
    return jsonify({
        "success": True,
        "message": "存款統計查詢完成",
        "data": row,
    })


@python_flask.route("/api/Query_deposit_count", methods=["POST"])
def api_query_deposit_count():
    data = request.get_json(silent=True) or {}
    merchant_code = _merchant_code_from_request(data)
    raw_deposit_count = data.get("deposit_count")

    if not merchant_code:
        return jsonify({"success": False, "message": "請提供平台"}), 400
    if raw_deposit_count is None or str(raw_deposit_count).strip() == "":
        return jsonify({"success": False, "message": "請填寫存款次數"}), 400
    try:
        deposit_count = int(str(raw_deposit_count).strip())
    except (TypeError, ValueError):
        return jsonify({"success": False, "message": "deposit_count 格式錯誤"}), 400

    row = DEPOSIT_DATA.get_customers_by_deposit_count(merchant_code, deposit_count)
    if not row:
        return jsonify({"success": False, "message": "查無存款次數符合的玩家"}), 404
    return jsonify({
        "success": True,
        "message": "已找出存款次數符合的玩家",
        "data": row,
    })

@python_flask.route("/api/bet_data", methods=["POST"])
def api_bet_data():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    platforms = data.get("platforms") or []
    if isinstance(platforms, str):
        platforms = [platforms]
    merchant_code = ((platforms[0] if platforms else None) or data.get("merchant_code") or "").strip()
    if not username or not merchant_code:
        return jsonify({"success": False, "message": "請提供玩家帳號與平台"}), 400
    customer_id = Customer_id.main(username, merchant_code, 1)
    if not customer_id:
        return jsonify({"success": False, "message": "查無玩家 ID"}), 404
    row = DEPOSIT_DATA.get_odsdb_data_bet(customer_id)
    if not row:
        return jsonify({"success": False, "message": "查無投注統計"}), 404
    return jsonify({
        "success": True,
        "kind": "bet_data",
        "message": "投注統計查詢完成",
        "data": row,
    })
 

@python_flask.route("/api/Create_FreeSpin_Event", methods=["POST"])
def api_create_free_spin_event():
    data = request.get_json(silent=True) or {}
    platforms = data.get("platforms") or ["gi8viet"]
    merchant_code = ((platforms[0] if platforms else None) or data.get("merchant_code") or "").strip()
    if not merchant_code:
        return jsonify({"success": False, "message": "請提供平台"}), 400
    print(merchant_code)
    result = create_free_spin_event.implement(merchant_code)
    if result:
        return jsonify({"success": True, "message": "Create Free Spin Event Successfully"})
    else:
        return jsonify({"success": False, "message": "Create Free Spin Event Failed"}), 500


@python_flask.route('/api/create_qa_task', methods=['POST'])
def api_create_qa_task():
    data = request.get_json(silent=True) or {}
    tcg_keys_raw = data.get("tcg_keys", "")

    if isinstance(tcg_keys_raw, list):
        tcg_keys = [str(k).strip().upper() for k in tcg_keys_raw if str(k).strip()]
    else:
        tcg_keys = [k.strip().upper() for k in str(tcg_keys_raw).replace(",", " ").split() if k.strip()]

    assignee = str(data.get("assignee") or "").strip()
    try:
        tasktype = int(data.get("task_type") or data.get("Tasktype") or 1)
    except (TypeError, ValueError):
        tasktype = 1
    if tasktype not in (1, 2):
        tasktype = 1
    if not tcg_keys:
        return jsonify({"success": False, "message": "請提供 TCG 單號"}), 400
    try:
        results = []
        for tcg_key in tcg_keys:
            summary, reporter = create_qa_task.get_issue(tcg_key)
            title = create_qa_task.qa_task_title(summary, tasktype)
            new_key = create_qa_task.create_qa_task(
                tcg_key, summary, reporter, tasktype, assignee=assignee
            )
            if new_key is not None:
                results.append({
                    "tcg_key": tcg_key,
                    "new_key": new_key,
                    "summary": title,
                    "url": f"{create_qa_task.JIRA_BASE_URL}/browse/{new_key}"
                })
            else:
                results.append({
                    "tcg_key": tcg_key,
                    "new_key": None,
                    "summary": title,
                    "url": None,
                    "error": f"無法建立 QA 任務，請檢查 TCG 單號 {tcg_key} 是否存在或有權限"
                })
        return jsonify({"success": True, "message": "建立成功", "data": results}), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500


BUG_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
BUG_IMAGE_MAX_BYTES = 10 * 1024 * 1024


def _bug_attachment_uploads(file_storages):
    uploads = []
    for storage in file_storages or []:
        filename = (getattr(storage, "filename", None) or "").strip()
        if not filename:
            continue
        ext = Path(filename).suffix.lower()
        if ext not in BUG_IMAGE_EXTS:
            continue
        content = storage.read()
        if not content or len(content) > BUG_IMAGE_MAX_BYTES:
            continue
        uploads.append((filename, content, storage.mimetype or "application/octet-stream"))
    return uploads


@python_flask.route('/api/create_bug', methods=['POST'])
def api_create_bug():
    attachments = []
    if request.content_type and "multipart/form-data" in request.content_type:
        data = request.form
        attachments = _bug_attachment_uploads(request.files.getlist("attachments"))
    else:
        data = request.get_json(silent=True) or {}
    summary = str(data.get("summary") or "").strip()
    description = str(data.get("description") or "").strip()
    expected = str(data.get("expected") or "").strip()
    actual = str(data.get("actual") or "").strip()
    fix_version = data.get("fix_version") or data.get("fixVersions") or ""
    component = data.get("component") or data.get("components") or ""
    related_key = str(data.get("related_key") or data.get("tcg_key") or "").strip()
    environment = str(data.get("environment") or create_bug.DEFAULT_ENVIRONMENT).strip()
    device = str(data.get("device") or create_bug.DEFAULT_DEVICE).strip()
    priority = str(data.get("priority") or create_bug.DEFAULT_PRIORITY).strip()

    if not summary:
        return jsonify({"success": False, "message": "請提供 Bug 標題"}), 400
    if not str(fix_version).strip():
        return jsonify({"success": False, "message": "請提供 Fix Version/s"}), 400
    if not str(component).strip():
        return jsonify({"success": False, "message": "請提供 Component/s"}), 400

    try:
        new_key, error = create_bug.create_bug(
            summary,
            description,
            fix_version,
            component,
            environment=environment,
            device=device,
            priority=priority,
            expected=expected,
            actual=actual,
            related_key=related_key,
            attachments=attachments,
        )
        item = {
            "new_key": new_key,
            "summary": summary,
            "related_key": related_key.upper() if related_key else "",
            "attachments": len(attachments),
            "url": f"{create_bug.JIRA_BASE_URL}/browse/{new_key}" if new_key else None,
        }
        if new_key is None:
            item["error"] = error or "無法建立 Bug，請檢查 Fix Version / Component 名稱是否正確"
            return jsonify({
                "success": False,
                "kind": "create_bug",
                "message": item["error"],
                "data": [item],
            }), 400
        if error:
            item["error"] = error
        return jsonify({
            "success": True,
            "kind": "create_bug",
            "message": error or "建立 Bug 成功",
            "data": [item],
        }), 200
    except Exception as e:
        return jsonify({"success": False, "kind": "create_bug", "message": str(e)}), 500


@python_flask.route("/api/qa_jira_fill/folders", methods=["GET"])
def api_qa_jira_fill_folders():
    query = request.args.get("q", "")
    try:
        return jsonify({
            "success": True,
            "data": qa_jira_fill.list_project_folders(query, request.args.get("jira", "")),
        })
    except Exception as exc:
        logging.error("列出 Drive 專案資料夾失敗: %s", exc)
        return jsonify({"success": False, "message": str(exc), "data": []}), 500


@python_flask.route("/api/qa_jira_fill/tickets", methods=["GET"])
def api_qa_jira_fill_tickets():
    try:
        return jsonify({
            "success": True,
            "data": qa_jira_fill.list_ticket_folders(
                request.args.get("parent_id", ""),
                request.args.get("parent_name", ""),
                request.args.get("q", ""),
            ),
        })
    except Exception as exc:
        logging.error("列出 TCG 單資料夾失敗: %s", exc)
        return jsonify({"success": False, "message": str(exc), "data": []}), 500


@python_flask.route("/api/qa_jira_fill/files", methods=["GET"])
def api_qa_jira_fill_files():
    return jsonify({"success": True, "data": qa_jira_fill.list_screenshots()})


@python_flask.route("/api/qa_jira_fill/history", methods=["GET"])
def api_qa_jira_fill_history():
    return jsonify({"success": True, "data": qa_jira_fill.load_history()})


@python_flask.route("/api/qa_jira_fill", methods=["POST"])
def api_qa_jira_fill():
    if request.content_type and "multipart/form-data" in request.content_type:
        data = request.form
        uploads = _bug_attachment_uploads(request.files.getlist("attachments"))
    else:
        data = request.get_json(silent=True) or {}
        uploads = []
    try:
        record = qa_jira_fill.fill(
            data.get("jira") or data.get("issue_key"),
            data.get("result"),
            data.get("note") or "",
            uploads,
            data.get("folder_id") or "",
            data.get("folder_name") or "",
            data.get("ticket_folder_id") or "",
            data.get("ticket_folder_name") or "",
            data.get("link_only"),
            data.get("task_type") or data.get("Tasktype") or 1,
            data.get("assignee") or "",
        )
        return jsonify({
            "success": bool(record.get("success")),
            "kind": "qa_jira_fill",
            "message": record["message"],
            "data": record,
        }), (200 if record.get("success") else 400)
    except Exception as exc:
        logging.error("Jira 回填失敗: %s", exc)
        return jsonify({
            "success": False,
            "kind": "qa_jira_fill",
            "message": str(exc),
        }), 400


@python_flask.route("/api/jira_fix_versions", methods=["GET"])
def api_jira_fix_versions():
    query = request.args.get("q", "")
    try:
        return jsonify({"success": True, "data": create_bug.search_fix_versions(query)})
    except Exception as e:
        logging.error("搜尋 Fix Version 失敗: %s", e)
        return jsonify({"success": False, "message": str(e), "data": []}), 500


@python_flask.route("/api/jira_components", methods=["GET"])
def api_jira_components():
    query = request.args.get("q", "")
    try:
        return jsonify({"success": True, "data": create_bug.search_components(query)})
    except Exception as e:
        logging.error("搜尋 Component 失敗: %s", e)
        return jsonify({"success": False, "message": str(e), "data": []}), 500


@python_flask.route("/api/jira_users", methods=["GET"])
def api_jira_users():
    query = request.args.get("q", "")
    try:
        return jsonify({"success": True, "data": create_qa_task.search_users(query)})
    except Exception as e:
        logging.error("搜尋 Jira 使用者失敗: %s", e)
        return jsonify({"success": False, "message": str(e), "data": []}), 500


@python_flask.route("/api/jira_issues", methods=["GET"])
def api_jira_issues():
    query = request.args.get("q", "")
    try:
        return jsonify({"success": True, "data": create_bug.search_issues(query)})
    except Exception as e:
        logging.error("搜尋關聯單失敗: %s", e)
        return jsonify({"success": False, "message": str(e), "data": []}), 500


@python_flask.route("/api/jira_open_issues", methods=["POST"])
def api_jira_open_issues():
    """我的未結案：撈指派給自己的未結案 Jira 單（與每日提醒共用 jira_daily_reminder）。"""
    body = request.get_json(silent=True) or {}
    assignee = str(body.get("assignee") or "").strip()
    if not assignee:
        return jsonify({"success": False, "kind": "jira_open_issues", "message": "請提供 Jira 帳號（assignee）"}), 400
    try:
        result = jira_daily_reminder.fetch_open_issues(assignee)
        return jsonify(
            {
                "success": True,
                "kind": "jira_open_issues",
                "useModal": True,
                "modalWide": True,
                "modalHideTabs": True,
                "modalTitle": f"{result['user']} 的未結案",
                "modalEyebrow": "JIRA · OPEN ISSUES",
                "message": (
                    f"{result['user']}：QA Task（Open／In Progress）{len(result['qa_open'])} 張，"
                    f"其他未結案 {len(result['others'])} 張"
                ),
                "data": result,
            }
        )
    except Exception as e:
        logging.error("撈未結案 Jira 失敗: %s", e)
        return jsonify({"success": False, "kind": "jira_open_issues", "message": str(e)}), 500


@python_flask.route('/api/calculate_workdays', methods=['POST'])
def api_calculate_workdays():
    data = request.get_json(silent=True) or {}
    tp_key_raw = data.get("tp_key", "")
    assignee = (data.get("assignee") or "").strip()

    if isinstance(tp_key_raw, list):
        tp_key = (tp_key_raw[0] if tp_key_raw else "").strip().upper()
    else:
        tp_key = str(tp_key_raw or "").strip().upper()

    if not assignee:
        return jsonify({"success": False, "message": "請提供 Jira 帳號（assignee）"}), 400

    date_from = calculate_workdays.normalize_date(data.get("date_from"))
    date_to = calculate_workdays.normalize_date(data.get("date_to"))
    if date_from and date_to and date_from > date_to:
        return jsonify({"success": False, "message": "開始日期不能晚於結束日期"}), 400

    try:
        include_reporter = str(data.get("include_reporter", "")).lower() in ("1", "true", "yes")
        if tp_key:
            tasks = calculate_workdays.fetch_qa_tasks_by_tp(
                tp_key, assignee, date_from, date_to, include_reporter=include_reporter
            )
        else:
            tasks = calculate_workdays.fetch_qa_tasks_by_assignee(
                assignee, date_from, date_to, include_reporter=include_reporter
            )
        report = calculate_workdays.build_report(tp_key, assignee, tasks, date_from, date_to)
        if tasks:
            message = "查詢成功"
        elif tp_key:
            message = (
                f"查無符合的 QA Task（帳號 {assignee}、TP {tp_key}"
                f"{f'、日期 {date_from}~{date_to}' if date_from or date_to else ''}）。"
                "請確認 Jira 帳號、TP 單號，或先清除日期區間再試。"
            )
        else:
            message = (
                f"帳號 {assignee} 底下沒有 QA Task"
                f"{f'（日期 {date_from}~{date_to}）' if date_from or date_to else ''}。"
                "請確認 Jira 帳號是否正確，或先清除日期區間再試。"
            )
        return jsonify({"success": True, "message": message, "data": report}), 200
    except Exception as e:
        logging.error("calculate_workdays error: %s", e)
        return jsonify({"success": False, "message": str(e)}), 500


@python_flask.route('/api/excel-progress', methods=['GET'])
def api_excel_progress():
    """從 Google Drive 試算表讀取各 TCG 分頁進度（excel_progress.check_progress）。"""
    google_sheet_id = request.args.get("sheet_id", "").strip()
    if not google_sheet_id:
        return jsonify({"success": False, "message": "請輸入 Google Sheet ID 或試算表連結"}), 400
    try:
        from excel_progress import check_progress_rows, parse_google_sheet_id

        file_id = parse_google_sheet_id(google_sheet_id)
        rows = check_progress_rows(google_sheet_id)
        return jsonify(
            {
                "success": True,
                "message": f"共 {len(rows)} 張 TCG 分頁",
                "data": {
                    "sheets": rows,
                    "total_count": len(rows),
                    "sheet_id": file_id,
                },
            }
        )
    except ValueError as e:
        return jsonify({"success": False, "message": str(e)}), 400
    except FileNotFoundError as e:
        logging.error("excel_progress credentials missing: %s", e)
        return jsonify({"success": False, "message": str(e)}), 500
    except Exception as e:
        logging.error("excel_progress error: %s", e)
        return jsonify({"success": False, "message": str(e)}), 500


@python_flask.route('/upload_excel', methods=['POST'])
def upload_excel():
    file=request.files.get('file')
    if not file:
        return jsonify({'message': '沒有選擇檔案'}), 400
    try:
        df=pd.read_excel(file,sheet_name=0)

        full_dupes=df[df.duplicated(keep=False)]
        if  not full_dupes.empty:
            data={
                'message': f"發現 {len(full_dupes)} 筆重複資料",
                'full_dupes':full_dupes.to_dict(orient='records')
            }
            return Response(
                json.dumps(data, ensure_ascii=False,indent=4),
                content_type="application/json; charset=utf-8"
            ), 200
        elif full_dupes.empty:
            data={
                'message': '沒有完全重複的資料'
            }
            return Response(
                json.dumps(data, ensure_ascii=False,indent=4),
                content_type="application/json; charset=utf-8"
            ), 200
        
        elif df['订单号'].nunique()==len(df):
            data={
                'message': '沒有完全重複的資料'
            }
            return Response(
                json.dumps(data, ensure_ascii=False,indent=4),
                content_type="application/json; charset=utf-8"
            ), 200
        else:
            full_dupes=df[df.duplicated(subset=["订单号"], keep=False)]
            data={
                'message': f"發現 {len(full_dupes)} 筆重複資料",
                'data':full_dupes.to_dict(orient='records')
            }
            return Response(
                json.dumps(data, ensure_ascii=False,indent=4),
                content_type="application/json; charset=utf-8"
            ), 200
    except Exception as e:
        print(f"上傳檔案錯誤{e}")
        data={
             'message': f'上傳檔案錯誤: {str(e)}', 'full_dupes': []
        }
        return Response(
                json.dumps(data, ensure_ascii=False,indent=4),
                content_type="application/json; charset=utf-8"
            ), 500
@python_flask.route('/Compare_Two_Excel', methods=['POST']) 
def Compare_Two_Excel():
    key="用户名"
    file_1=request.files.get("file1")
    file_2=request.files.get("file2")
    if not file_1 or not file_2:
         return jsonify({'message': '沒有選擇檔案'}), 400
    set1=set(pd.read_excel(file_1)[key])
    set2=set(pd.read_excel(file_2)[key])

    if set1==set2:
        return jsonify({'message':'excel username一樣'})
    else:
        
        different_file1=sorted(set1-set2)
        different_file2=sorted(set2-set1)
        print("兩個set沒有一樣")
        print(different_file1)
        print(different_file2)
        return jsonify({
             'message':'兩個set沒有一樣',
             'different_file1':different_file1,
             'different_file2':different_file2
                        })



if __name__ == "__main__":
    try:
        python_flask.run(host='0.0.0.0',port=9831,debug=True)
    except Exception as e:
        print(f"啟動錯誤{e}")