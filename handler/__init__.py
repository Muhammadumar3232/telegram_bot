from aiogram import Router
from handler import start, about_us , ariza ,contact , aloqa ,language , rus_language, rus_about , rus_ariza, rus_contact ,rus_language , rus_aloqa , chegirma


def setup_message_router():
    router = Router()
    router.include_router(start.router)
    router.include_router(about_us.router)
    router.include_router(ariza.router)
    router.include_router(contact.router)
    router.include_router(aloqa.router)
    router.include_router(language.router)
    router.include_router(rus_language.router)
    router.include_router(rus_about.router)
    router.include_router(rus_ariza.router)
    router.include_router(rus_contact.router)
    router.include_router(rus_aloqa.router)
    router.include_router(chegirma.router)
    return router