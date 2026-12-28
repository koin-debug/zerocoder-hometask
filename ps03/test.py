# import asyncio

from googletrans import Translator

# async def main() -> None:
#     async with Translator() as translator:
#         res = await translator.translate("cat", src="en", dest="ru")
#         print("type:", type(res))
#         print("text:", repr(getattr(res, "text", None)))
#         print("src/dest:", getattr(res, "src", None), getattr(res, "dest", None))


# asyncio.run(main())

Translator().translate("cat", dest="ru")