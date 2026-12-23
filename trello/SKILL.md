---
name: trello
name_ar: "Trello للوحات والمهام"
name_zh: "Trello 看板管理"
description_ar: "إدارة لوحات Trello وقوائمه وبطاقاته عبر Trello REST API."
description: Manage Trello boards, lists, and cards via the Trello REST API.
description_zh: "经 Trello REST API 管理看板、列表与卡片：建卡、移动、归档与检查清单。要用命令行操作 Trello 时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Create a card on our sprint board"
  - "Move these cards to done"
examples_zh:
  - "在迭代看板上建一张卡"
  - "把这几张卡挪到已完成"
examples_ar:
  - "أنشئ بطاقة على لوحة السبرنت لدينا"
  - "انقل هذه البطاقات إلى مكتمل"
author: OpenClaw
version: 1.0.0
tags:
  - trello
  - productivity
  - openclaw
license: MIT
---

# Trello Skill

Manage Trello boards, lists, and cards directly from OpenClaw.

## Setup

1. Get your API key: https://trello.com/app-key
2. Generate a token (click "Token" link on that page)
3. Set environment variables:
   ```bash
   export TRELLO_API_KEY="your-api-key"
   export TRELLO_TOKEN="your-token"
   ```

## Usage

All commands use curl to hit the Trello REST API.

### List boards

```bash
curl -s "https://api.trello.com/1/members/me/boards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" | jq '.[] | {name, id}'
```

### List lists in a board

```bash
curl -s "https://api.trello.com/1/boards/{boardId}/lists?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" | jq '.[] | {name, id}'
```

### List cards in a list

```bash
curl -s "https://api.trello.com/1/lists/{listId}/cards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" | jq '.[] | {name, id, desc}'
```

### Create a card

```bash
curl -fsS -X POST "https://api.trello.com/1/cards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" \
  --data-urlencode "idList={listId}" \
  --data-urlencode "name=Card Title" \
  --data-urlencode "desc=Card description"
```

### Move a card to another list

```bash
curl -fsS -X PUT "https://api.trello.com/1/cards/{cardId}?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" \
  --data-urlencode "idList={newListId}"
```

### Add a comment to a card

```bash
curl -fsS -X POST "https://api.trello.com/1/cards/{cardId}/actions/comments?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" \
  --data-urlencode "text=Your comment here"
```

### Archive a card

```bash
curl -fsS -X PUT "https://api.trello.com/1/cards/{cardId}?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" \
  --data-urlencode "closed=true"
```

## Notes

- Board/List/Card IDs can be found in the Trello URL or via the list commands
- The API key and token provide full access to your Trello account - keep them secret!
- Rate limits: 300 requests per 10 seconds per API key; 100 requests per 10 seconds per token; `/1/members` endpoints are limited to 100 requests per 900 seconds

## Examples

```bash
# Get all boards
curl -s "https://api.trello.com/1/members/me/boards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN&fields=name,id" | jq

# Find a specific board by name
curl -s "https://api.trello.com/1/members/me/boards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" | jq '.[] | select(.name | contains("Work"))'

# Get all cards on a board
curl -s "https://api.trello.com/1/boards/{boardId}/cards?key=$TRELLO_API_KEY&token=$TRELLO_TOKEN" | jq '.[] | {name, list: .idList}'
```
