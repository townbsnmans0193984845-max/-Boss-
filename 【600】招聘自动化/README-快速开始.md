# 快速开始指南

> 3小时内完成Boss直聘自动化脚本

---

## 📦 第一步：安装依赖（5分钟）

### Windows用户

```bash
# 1. 确保已安装Python 3.10+
python --version

# 2. 安装Playwright
pip install playwright

# 3. 下载浏览器
playwright install chromium
```

### macOS/Linux用户

```bash
# 1. 确保已安装Python 3.10+
python3 --version

# 2. 安装Playwright
pip3 install playwright

# 3. 下载浏览器
playwright install chromium
```

### 如果遇到问题

```bash
# 使用国内镜像加速
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple playwright

# 或者使用conda
conda install -c conda-forge playwright
playwright install chromium
```

---

## 🚀 第二步：运行脚本（1分钟）

```bash
# 进入脚本目录
cd 【600】招聘自动化

# 运行脚本
python boss_auto_simple.py
```

---

## 📱 第三步：手动登录（1分钟）

1. 脚本会自动打开Chrome浏览器
2. 访问Boss直聘登录页面
3. **手动扫码或输入账号密码登录**
4. 登录成功后，回到终端窗口
5. **按回车键**继续

---

## 🤖 第四步：自动运行（自动）

脚本会自动执行：

```
✅ 寻找候选人
✅ 点击"打招呼"按钮
✅ 等待60秒
✅ 重复10次（可配置）
✅ 保存数据到 candidates.csv
```

---

## 📊 查看结果

### CSV文件

打开 `candidates.csv` 查看：

```csv
name,position,salary,wechat,greeted_at,status
张三,Python工程师,15-25K,未收集,2026-03-25 15:30:00,已打招呼
李四,Java工程师,20-30K,未收集,2026-03-25 15:31:00,已打招呼
```

### 截图文件

如果启用了截图功能，会保存：

- `screenshot_before_1.png` - 点击前截图
- `screenshot_after_1.png` - 点击后截图

---

## ⚙️ 修改配置

编辑 `boss_auto_simple.py` 文件顶部的 `CONFIG`：

```python
CONFIG = {
    'greeting_interval': 60,  # 改成30秒试试
    'max_greetings': 10,      # 改成5次测试
    'output_file': 'candidates.csv',
    'headless': False,        # False=显示浏览器
    'slow_mo': 1000,          # 操作慢一点
    'screenshot': True,       # 是否截图
}
```

---

## 🐛 常见问题

### Q1: 提示找不到模块

```bash
# 重新安装
pip install -r requirements.txt
```

### Q2: 浏览器无法启动

```bash
# 重新下载浏览器
playwright install chromium --force
```

### Q3: 找不到候选人元素

**原因**: Boss直聘页面结构变化

**解决**:
1. 按F12打开开发者工具
2. 找到候选人卡片的CSS选择器
3. 修改脚本中的 `selectors` 列表

### Q4: 点击按钮失败

**原因**: 按钮选择器不对

**解决**:
1. 在浏览器中检查按钮元素
2. 复制CSS选择器
3. 更新 `button_selectors` 列表

---

## 🧪 测试模式

先小规模测试：

```python
CONFIG = {
    'greeting_interval': 10,  # 快速测试，10秒
    'max_greetings': 3,       # 只测试3次
    'screenshot': True,       # 开启截图方便调试
}
```

确认没问题后，再改成：

```python
CONFIG = {
    'greeting_interval': 60,  # 正式间隔
    'max_greetings': 50,      # 更多次数
    'screenshot': False,      # 关闭截图提升速度
}
```

---

## 📈 下一步优化

### 基础版运行稳定后，可以添加：

1. **自动翻页**
   ```python
   # 在main_loop中添加翻页逻辑
   next_button = await page.query_selector('.next-page')
   if next_button:
       await next_button.click()
   ```

2. **去重功能**
   ```python
   # 读取已有的CSV，避免重复
   greeted_ids = set()
   # 检查是否已打招呼
   if candidate_id in greeted_ids:
       continue
   ```

3. **飞书集成**
   ```python
   # 使用飞书API上传数据
   import feishu
   feishu.upload_to_table(candidates)
   ```

4. **智能间隔**
   ```python
   # 随机间隔，更像真人
   import random
   wait_time = random.randint(50, 70)
   ```

---

## ✅ 成功标志

看到以下输出说明成功：

```
[00123s] ✅ 已打招呼
[00125s] ✅ 已记录
[00185s] ✅ 找到 10 个候选人
[00245s] ✅ 已保存 3 条数据到 candidates.csv
```

---

## 💡 小贴士

1. **首次运行**：使用小规模测试（3-5次）
2. **调整间隔**：根据实际情况调整等待时间
3. **保存截图**：调试时开启，正式运行关闭
4. **备份数据**：定期备份CSV文件
5. **监控运行**：初期建议看着运行

---

**现在就开始吧！** 🎉

有任何问题随时问我。
