import aiohttp
from constants import (
    USERAGENT,
    get_account,
    RELEASEVERSION,
    SUPPORTED_REGIONS,
)
from rich import print
from models import AccessTokenResponse, FFGuestAccount
import asyncio
from generated.freefire import (
    LoginReq,
    LoginRes,
    GetPlayerPersonalShow,
    AccountPersonalShowInfo,
    PlayerAccountSearchRes,
    PlayerAccountSearchReq,
)
from utils import encrypt_request


async def get_access_token(
    account: FFGuestAccount, session: aiohttp.ClientSession
) -> AccessTokenResponse:
    headers = {
        "User-Agent": USERAGENT,
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
        "Content-Type": "application/x-www-form-urlencoded",
    }

    payload = {
        "uid": account.uid,
        "password": account.password,
        "response_type": "token",
        "client_type": "2",
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067",
    }

    async with session.post(
        "https://ffmconnect.live.gop.garenanow.com/oauth/guest/token/grant",
        headers=headers,
        data=payload,
    ) as resp:
        if resp.status == 200:
            data = await resp.json()
            return AccessTokenResponse(**data)
        else:
            error = await resp.text()
            raise Exception(
                f"request failed with status code : {resp.status} message : {error}"
            )


async def create_jwt_token(
    region: SUPPORTED_REGIONS, session: aiohttp.ClientSession
) -> LoginRes:
    account = get_account(region=region)
    resp = await get_access_token(account=account, session=session)
    login_request = LoginReq(
        open_id=resp.open_id,
        open_id_type="4",
        login_token=resp.access_token,
        orign_platform_type=str(resp.platform),
    )
    cipher_text = encrypt_request(login_request.SerializeToString())

    async with session.post(
        "https://loginbp.ggblueshark.com/MajorLogin",
        headers={
            "User-Agent": USERAGENT,
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
            "Content-Type": "application/octet-stream",
            "Expect": "100-continue",
            "X-Unity-Version": "2018.4.11f1",
            "X-GA": "v1 1",
            "ReleaseVersion": RELEASEVERSION,
        },
        data=cipher_text,
    ) as resp:
        resp_data = await resp.read()
        return LoginRes.FromString(resp_data)


async def get_account_info(
    session: aiohttp.ClientSession, uid: int, login_info: LoginRes
) -> AccountPersonalShowInfo:
    req = GetPlayerPersonalShow(a=uid, b=7)
    cipher_text = encrypt_request(req.SerializeToString())

    async with session.post(
        login_info.server_url + "/GetPlayerPersonalShow",
        headers={
            "User-Agent": USERAGENT,
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
            "Content-Type": "application/octet-stream",
            "Expect": "100-continue",
            "Authorization": f"Bearer {login_info.token}",
            "X-Unity-Version": "2018.4.11f1",
            "X-GA": "v1 1",
            "ReleaseVersion": RELEASEVERSION,
        },
        data=cipher_text,
    ) as resp:
        data = await resp.read()
        return AccountPersonalShowInfo.FromString(data)


async def search_player_by_name(
    name: str, login_info: LoginRes, session: aiohttp.ClientSession
) -> PlayerAccountSearchRes:
    req = PlayerAccountSearchReq(nickname=name)
    cipher_text = encrypt_request(req.SerializeToString())

    async with session.post(
        login_info.server_url + "/FuzzySearchAccountByName",
        headers={
            "X-Unity-Version": "2018.4.11f1",
            "ReleaseVersion": RELEASEVERSION,
            "Content-Type": "application/x-www-form-urlencoded",
            "X-GA": "v1 1",
            "Authorization": f"Bearer {login_info.token}",
            "User-Agent": USERAGENT,
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
        },
        data=cipher_text,
    ) as resp:
        data = await resp.read()
        return PlayerAccountSearchRes.FromString(data)


async def main():
    async with aiohttp.ClientSession() as session:
        login_info = await create_jwt_token(region="IND", session=session)
        resp = await search_player_by_name("ajjubhai94", login_info=login_info, session=session)
        print(resp)
        
        # uid = 2055725498
        # resp = await get_account_info(session=session , uid=uid , login_info=login_info)
        # print(resp)
        # resp.
if __name__ == "__main__":
    asyncio.run(main())
