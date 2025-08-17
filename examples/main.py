from api import create_jwt_token , get_account_info
import aiohttp
import asyncio


async def main():
    async with aiohttp.ClientSession() as session:
        login_info = await create_jwt_token(region="IND", session=session)
        uid = 2055725498
        resp = await get_account_info(session=session , uid=uid , login_info=login_info)
        print(resp)
       
if __name__ == "__main__":
    asyncio.run(main())