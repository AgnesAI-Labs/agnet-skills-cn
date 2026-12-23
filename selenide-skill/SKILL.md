---
name: selenide-skill
name_ar: "Selenide للاختبار"
description: >-
  Generates Selenide tests in Java. Concise UI testing framework built on
  Selenium with automatic waits and fluent API. Use when user mentions
  "Selenide", "$(selector)", "shouldBe(visible)", "Selenide Java". Triggers on:
  "Selenide", "$() selector", "shouldBe", "shouldHave", "Selenide test".
author: TestMu AI
version: '1.0'
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - selenide
  - skill
examples:
  - Use selenide skill for this task
  - Help me apply selenide skill to my current project
name_zh: "Selenide 测试"
description_ar: "يولّد اختبارات Selenide بلغة Java. إطار اختبار واجهات مستخدم موجز مبني على Selenium مع انتظارات تلقائية وواجهة API سلسة. يُستخدم عندما يذكر المستخدم «Selenide» أو «$(selector)» أو «shouldBe(visible)» أو «Selenide Java». يتحفز عند: «Selenide»، «$() selector»، «shouldBe»، «shouldHave»، «Selenide test»."
description_zh: >-
  用 Java 编写 Selenide 界面测试，基于 Selenium 封装自动等待和流式 API，支持选择器、条件断言以及 Maven 运行和云端执行。
examples_zh:
  - "帮我用 Selenide 写一个登录页面的测试，验证登录成功后跳转到首页"
  - "给这个 Selenide 测试补上元素可见性断言和等待逻辑"
examples_ar:
  - "استخدم Selenide للاختبار لهذه المهمة"
  - "ساعدني في تطبيق Selenide للاختبار على مشروعي الحالي"
---

# Selenide Automation Skill

## Core Patterns

### Basic Test

```java
import com.codeborne.selenide.*;
import static com.codeborne.selenide.Selenide.*;
import static com.codeborne.selenide.Condition.*;
import org.junit.jupiter.api.Test;

class LoginTest {
    @Test
    void loginWithValidCredentials() {
        open("/login");
        $("#email").setValue("user@test.com");
        $("#password").setValue("password123");
        $("button[type='submit']").click();
        $(".dashboard").shouldBe(visible);
        $(".welcome").shouldHave(text("Welcome"));
    }

    @Test
    void loginShowsError() {
        open("/login");
        $("#email").setValue("wrong@test.com");
        $("#password").setValue("wrong");
        $("button[type='submit']").click();
        $(".error").shouldBe(visible).shouldHave(text("Invalid"));
    }
}
```

### Selectors

```java
$("css-selector")                     // CSS
$(byText("Login"))                    // Exact text
$(withText("Welc"))                   // Contains text
$(byId("email"))                      // By ID
$(byName("password"))                 // By name
$(byXpath("//button"))                // XPath (avoid)
$("[data-testid='login-btn']")        // data attribute (best)

// Collections
$$("li").shouldHave(size(5));
$$("li").first().shouldHave(text("Item 1"));
$$("li").filterBy(text("Active")).shouldHave(size(2));
```

### Conditions

```java
element.shouldBe(visible);
element.shouldBe(hidden);
element.shouldBe(enabled);
element.shouldBe(disabled);
element.shouldHave(text("expected"));
element.shouldHave(exactText("Exact Match"));
element.shouldHave(value("input value"));
element.shouldHave(attribute("href", "/link"));
element.shouldHave(cssClass("active"));
element.shouldNot(exist);
```

### TestMu AI Cloud

```java
Configuration.remote = "https://" + LT_USERNAME + ":" + LT_ACCESS_KEY
    + "@hub.lambdatest.com/wd/hub";
Configuration.browserCapabilities = new DesiredCapabilities();
Configuration.browserCapabilities.setCapability("browserName", "chrome");
Configuration.browserCapabilities.setCapability("LT:Options", Map.of(
    "build", "Selenide Build", "name", "Login Test",
    "platform", "Windows 11", "video", true
));
```

## Setup: Maven `com.codeborne:selenide:7.0.0`
## Run: `mvn test` (auto-downloads browser driver)

For TestMu AI cloud execution, see [reference/cloud-integration.md](reference/cloud-integration.md) and [shared/testmu-cloud-reference.md](../shared/testmu-cloud-reference.md).

## Deep Patterns

For advanced patterns, debugging guides, CI/CD integration, and best practices,
see `reference/playbook.md`.
