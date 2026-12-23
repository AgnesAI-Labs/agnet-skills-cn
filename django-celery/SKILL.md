---
name: django-celery
name_ar: "Django وCelery"
name_zh: "Django Celery 任务"
description_ar: "معالجة المهام غير المتزامنة باستخدام Django وCelery. إدراج المهام في قوائم الانتظار، وإدارة العمال، ومعالجة الأخطاء، والجدولة. تكامل وسطاء Redis/RabbitMQ."
description: DjangoおよびCeleryを使用した非同期タスク処理。タスクキューイング、ワーカー管理、エラー処理、スケジューリング。Redis/RabbitMQ ブローカー統合。
description_zh: "Django 与 Celery 的异步任务处理：任务入队、worker 管理、错误处理与调度，支持 Redis/RabbitMQ broker 集成。需要后台任务能力时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Move email sending to a Celery task"
  - "Set up a periodic task schedule"
examples_zh:
  - "把发邮件改成 Celery 后台任务"
  - "配一个定时任务调度"
examples_ar:
  - "انقل إرسال البريد إلى مهمة Celery"
  - "أعدّ جدولًا للمهام الدورية"
author: Affaan Mustafa
version: 1.0.0
tags:
  - django
  - celery
  - development
  - affaan-m
license: MIT
---

# Django + Celery 非同期タスク

Django でのバックグラウンドジョブと非同期処理。

## 使用時期

- メール送信をバックグラウンドで実行
- 重い処理をスケジュール
- 定期的なタスクを実行（日報、クリーンアップ）
- 外部API呼び出しをキューイング
- 複雑なワークフローを調整

## セットアップ

### 1. Celery インストール

```bash
pip install celery redis
```

### 2. タスク定義

```python
from celery import shared_task

@shared_task
def send_email(recipient):
    # メール送信ロジック
    pass
```

### 3. ワーカー起動

```bash
celery -A myapp worker -l info
```

## タスク

### 非同期実行

```python
send_email.delay(recipient)  # すぐにキューに追加、非同期実行
```

### スケジューリング

```python
from celery.schedules import crontab

app.conf.beat_schedule = {
    'send-report-daily': {
        'task': 'app.tasks.send_report',
        'schedule': crontab(hour=9, minute=0),
    },
}
```

## エラーハンドリング

- [ ] リトライロジック実装
- [ ] デッドレター処理
- [ ] ロギング構成
- [ ] モニタリング設定（Flower）

詳細については、ドキュメントを参照してください。
