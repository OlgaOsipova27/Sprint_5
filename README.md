# Sprint_5

Файл test_registration.py содержит автотесты:
    test_registration_with_valid_data - регистрация с валидными email и пароль
    test_registration_with_invalid_email - регистрация пользователя c email не по маске  *******@*******.***
    test_registration_with_registred_email - регистрация уже существующего пользователя

Файл test_login.py содержит тест:
    test_login_registred_user - login зарегестрированного пользователя

Файл test_logout.py содержит тест:
    test_logout_registred_user - logout из профиля пользователя

Файл test_create_ad.py содержит тест:
    test_create_ad_unauth_user - при попытке разместить объявление не войдя в аккаунт выдает ошибку
    test_create_ad_auth_user - размещение объявления зарегестрированным пользователем