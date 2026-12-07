# مكتبة pytest_docker للغة APL

مكتبة pytest_docker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_docker`.

## التثبيت

```
عمار مكتبة تحميل pytest_docker
```

أو من داخل مشروعك:

```apl
استورد pytest_docker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_docker`، فلازم تكون متسطبة:

```
pip install pytest-docker
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_دوكير_بلوجين_جلب_دوكير_سيرفيسيس` | `pytest_docker.plugin.get_docker_services` | دالة |
| `بيتيست_دوكير_بلوجين_جلب_دوكير_يب` | `pytest_docker.plugin.get_docker_ip` | دالة |
| `بيتيست_دوكير_بلوجين_جلب_سيتوب_كوماند` | `pytest_docker.plugin.get_setup_command` | دالة |
| `بيتيست_دوكير_بلوجين_جلب_كلينوب_كوماند` | `pytest_docker.plugin.get_cleanup_command` | دالة |
| `بيتيست_دوكير_بلوجين_دوكير_كومبوس_يكسيكوتور` | `pytest_docker.plugin.DockerComposeExecutor` | دالة |
| `بيتيست_دوكير_بلوجين_دوكير_كومبوس_يكسيكوتور_يكسيكوت` | `pytest_docker.plugin.DockerComposeExecutor.execute` | دالة |
| `بيتيست_دوكير_بلوجين_سيرفيسيس` | `pytest_docker.plugin.Services` | دالة |
| `بيتيست_دوكير_بلوجين_سيرفيسيس_انتظار_ونتيل_ريسبونسيف` | `pytest_docker.plugin.Services.wait_until_responsive` | دالة |
| `بيتيست_دوكير_بلوجين_سيرفيسيس_بورت_فور` | `pytest_docker.plugin.Services.port_for` | دالة |
| `بيتيست_دوكير_بلوجين_كونتينيرس_سكوب` | `pytest_docker.plugin.containers_scope` | دالة |
| `بيتيست_دوكير_بلوجين_نص_إلى_قائمة` | `pytest_docker.plugin.str_to_list` | دالة |
| `بيتيست_دوكير_بلوجين_يكسيكوت` | `pytest_docker.plugin.execute` | دالة |
| `بيتيست_دوكير_بيتيست_ادوبتيون` | `pytest_docker.pytest_addoption` | دالة |
