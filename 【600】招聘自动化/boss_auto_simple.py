"""
Boss直聘自动化脚本 - 极简版
功能: 自动打招呼 + 收集信息
作者: Claudian
日期: 2026-03-25
"""

import asyncio
import csv
import time
from datetime import datetime
from pathlib import Path
from playwright.async_api import async_playwright

# ==================== 配置区 ====================
CONFIG = {
    # 打招呼配置
    'greeting_interval': 60,  # 间隔时间（秒）
    'max_greetings': 10,      # 最大打招呼次数（测试用，设小一点）

    # 页面配置
    'base_url': 'https://www.zhipin.com/web/user/?ka=header-login',
    'headless': False,        # 是否无头模式（False=显示浏览器）

    # 输出配置
    'output_file': 'candidates.csv',

    # 调试配置
    'slow_mo': 1000,          # 操作延迟（毫秒），模拟真人
    'screenshot': True,       # 是否截图保存
}

# ==================== 日志工具 ====================
class Logger:
    """简单的日志工具"""

    def __init__(self):
        self.start_time = time.time()

    def info(self, msg):
        elapsed = int(time.time() - self.start_time)
        print(f"[{elapsed:05d}s] ℹ️  {msg}")

    def success(self, msg):
        elapsed = int(time.time() - self.start_time)
        print(f"[{elapsed:05d}s] ✅ {msg}")

    def warning(self, msg):
        elapsed = int(time.time() - self.start_time)
        print(f"[{elapsed:05d}s] ⚠️  {msg}")

    def error(self, msg):
        elapsed = int(time.time() - self.start_time)
        print(f"[{elapsed:05d}s] ❌ {msg}")

# ==================== 主程序 ====================
class BossAutomation:
    """Boss直聘自动化"""

    def __init__(self, config):
        self.config = config
        self.logger = Logger()
        self.candidates = []
        self.greeting_count = 0
        self.browser = None
        self.context = None
        self.page = None

    async def run(self):
        """主运行函数"""
        try:
            self.logger.info("=" * 60)
            self.logger.info("🚀 Boss直聘自动化脚本启动")
            self.logger.info("=" * 60)

            # 启动浏览器
            await self.start_browser()

            # 用户手动登录
            await self.wait_for_login()

            # 主循环
            await self.main_loop()

            # 保存数据
            self.save_data()

            self.logger.success("=" * 60)
            self.logger.success(f"🎉 完成！共打招呼 {self.greeting_count} 人")
            self.logger.success(f"📄 数据已保存到 {self.config['output_file']}")
            self.logger.success("=" * 60)

        except KeyboardInterrupt:
            self.logger.warning("\n⚠️  用户中断")
            self.save_data()
        except Exception as e:
            self.logger.error(f"💥 发生错误: {e}")
            import traceback
            traceback.print_exc()
            self.save_data()
        finally:
            await self.cleanup()

    async def start_browser(self):
        """启动浏览器"""
        self.logger.info("📱 正在启动浏览器...")

        playwright = await async_playwright().start()

        self.browser = await playwright.chromium.launch(
            headless=self.config['headless'],
            slow_mo=self.config['slow_mo']
        )

        self.context = await self.browser.new_context(
            viewport={'width': 1280, 'height': 720},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        self.page = await self.context.new_page()

        # 访问登录页
        self.logger.info(f"🌐 正在访问 {self.config['base_url']}")
        await self.page.goto(self.config['base_url'])

        self.logger.success("浏览器启动成功")

    async def wait_for_login(self):
        """等待用户手动登录"""
        print("\n" + "=" * 60)
        print("⚠️  请在浏览器中手动登录Boss直聘账号")
        print("   方式1: 扫码登录")
        print("   方式2: 账号密码登录")
        print("\n✅ 登录成功后，请回到这里按回车键继续...")
        print("=" * 60 + "\n")

        input("按回车键继续...")

        # 等待页面跳转
        await asyncio.sleep(2)

        # 检查是否登录成功
        current_url = self.page.url
        self.logger.info(f"当前页面: {current_url}")

        if 'zhipin.com' in current_url:
            self.logger.success("✅ 登录检测成功")
        else:
            self.logger.warning("⚠️  可能未登录成功，继续尝试...")

    async def main_loop(self):
        """主循环"""
        self.logger.info("🔄 开始自动化流程...")
        self.logger.info(f"📊 计划打招呼 {self.config['max_greetings']} 次")
        self.logger.info(f"⏰ 每次间隔 {self.config['greeting_interval']} 秒")

        while self.greeting_count < self.config['max_greetings']:
            try:
                await self.process_one_candidate()

                if self.greeting_count < self.config['max_greetings']:
                    # 等待间隔时间
                    wait_time = self.config['greeting_interval']
                    self.logger.info(f"⏰ 等待 {wait_time} 秒...")
                    await asyncio.sleep(wait_time)

            except Exception as e:
                self.logger.error(f"处理候选人时出错: {e}")
                await asyncio.sleep(5)
                continue

    async def process_one_candidate(self):
        """处理一个候选人"""
        self.greeting_count += 1
        self.logger.info(f"\n{'='*60}")
        self.logger.info(f"👤 处理第 {self.greeting_count}/{self.config['max_greetings']} 个候选人")
        self.logger.info(f"{'='*60}")

        # 步骤1: 寻找候选人
        candidate = await self.find_candidate()
        if not candidate:
            self.logger.warning("未找到候选人，尝试刷新页面...")
            await self.page.reload()
            await asyncio.sleep(3)
            return

        # 步骤2: 获取基本信息
        info = await self.get_candidate_info(candidate)
        self.logger.info(f"📋 候选人信息: {info}")

        # 步骤3: 打招呼
        success = await self.greet_candidate(candidate)

        if success:
            # 记录数据
            info['greeted_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            info['status'] = '已打招呼'
            self.candidates.append(info)
            self.logger.success("✅ 已记录")

    async def find_candidate(self):
        """寻找候选人"""
        try:
            # 等待候选人列表加载
            # Boss直聘的候选人卡片选择器
            selectors = [
                '.job-card-wrapper',           # 职位卡片
                '.resume-preview-wrapper',     # 简历预览
                '[class*="candidate"]',        # 包含candidate的元素
                '[class*="job-card"]',         # 包含job-card的元素
            ]

            for selector in selectors:
                try:
                    await self.page.wait_for_selector(selector, timeout=5000)
                    candidates = await self.page.query_selector_all(selector)

                    if candidates:
                        self.logger.success(f"找到 {len(candidates)} 个候选人")
                        return candidates[0]  # 返回第一个

                except:
                    continue

            self.logger.warning("未找到候选人元素")
            return None

        except Exception as e:
            self.logger.error(f"寻找候选人失败: {e}")
            return None

    async def get_candidate_info(self, candidate):
        """获取候选人信息"""
        info = {
            'name': '未知',
            'position': '未知',
            'salary': '未知',
            'wechat': '未收集'
        }

        try:
            # 尝试获取名字
            name_selectors = ['.job-name', '.name', '[class*="name"]', 'h3']
            info['name'] = await self.get_text(candidate, name_selectors)

            # 尝试获取职位
            position_selectors = ['.job-title', '.position', '[class*="title"]']
            info['position'] = await self.get_text(candidate, position_selectors)

            # 尝试获取薪资
            salary_selectors = ['.salary', '[class*="salary"]', '.money']
            info['salary'] = await self.get_text(candidate, salary_selectors)

        except Exception as e:
            self.logger.warning(f"获取候选人信息失败: {e}")

        return info

    async def get_text(self, element, selectors):
        """从元素中获取文本"""
        for selector in selectors:
            try:
                el = await element.query_selector(selector)
                if el:
                    text = await el.text_content()
                    if text:
                        return text.strip()
            except:
                continue
        return '未知'

    async def greet_candidate(self, candidate):
        """打招呼"""
        try:
            # 滚动到候选人位置
            await candidate.scroll_into_view_if_needed()
            await asyncio.sleep(1)

            # 查找打招呼按钮
            button_selectors = [
                '.start-chat-btn',
                'button:has-text("立即沟通")',
                'button:has-text("打招呼")',
                'a:has-text("立即沟通")',
                '[class*="chat-btn"]',
                '[class*="greet"]',
            ]

            button = None
            for selector in button_selectors:
                try:
                    button = await candidate.query_selector(selector)
                    if button:
                        self.logger.success(f"找到打招呼按钮: {selector}")
                        break
                except:
                    continue

            if not button:
                # 尝试在整个页面查找
                for selector in button_selectors:
                    try:
                        button = await self.page.query_selector(selector)
                        if button:
                            self.logger.success(f"在页面找到打招呼按钮: {selector}")
                            break
                    except:
                        continue

            if button:
                # 点击前截图
                if self.config['screenshot']:
                    await self.page.screenshot(path=f"screenshot_before_{self.greeting_count}.png")

                # 点击按钮
                await button.click()
                self.logger.success("✅ 已点击打招呼按钮")

                # 等待响应
                await asyncio.sleep(2)

                # 点击后截图
                if self.config['screenshot']:
                    await self.page.screenshot(path=f"screenshot_after_{self.greeting_count}.png")

                return True
            else:
                self.logger.warning("未找到打招呼按钮")
                return False

        except Exception as e:
            self.logger.error(f"打招呼失败: {e}")
            return False

    def save_data(self):
        """保存数据到CSV"""
        if not self.candidates:
            self.logger.warning("没有数据需要保存")
            return

        try:
            output_file = Path(self.config['output_file'])

            # 写入CSV
            with open(output_file, 'w', newline='', encoding='utf-8-sig') as f:
                fieldnames = ['name', 'position', 'salary', 'wechat', 'greeted_at', 'status']
                writer = csv.DictWriter(f, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(self.candidates)

            self.logger.success(f"✅ 已保存 {len(self.candidates)} 条数据到 {output_file}")

            # 打印预览
            print("\n📊 数据预览:")
            print("-" * 80)
            for i, candidate in enumerate(self.candidates, 1):
                print(f"{i}. {candidate['name']} | {candidate['position']} | {candidate['salary']} | {candidate['status']}")
            print("-" * 80)

        except Exception as e:
            self.logger.error(f"保存数据失败: {e}")

    async def cleanup(self):
        """清理资源"""
        try:
            if self.browser:
                await self.browser.close()
            self.logger.info("浏览器已关闭")
        except:
            pass


# ==================== 入口 ====================
def main():
    """程序入口"""
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║           Boss直聘自动化脚本 - 极简版                      ║
    ║           作者: Claudian                                   ║
    ║           日期: 2026-03-25                                 ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    # 显示配置
    print("📋 当前配置:")
    print(f"   - 打招呼间隔: {CONFIG['greeting_interval']} 秒")
    print(f"   - 最大次数: {CONFIG['max_greetings']} 次")
    print(f"   - 输出文件: {CONFIG['output_file']}")
    print(f"   - 截图: {'是' if CONFIG['screenshot'] else '否'}")
    print()

    # 运行自动化
    automation = BossAutomation(CONFIG)
    asyncio.run(automation.run())


if __name__ == '__main__':
    main()
