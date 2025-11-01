import tkinter as tk
import random
import time
import threading

class DesktopTips:
    def __init__(self):
        # 提示语列表
        self.tips_list = [
            "多喝水，保持身体水分💧",
            "起来活动一下，缓解久坐疲劳🏃",
            "记得定时休息眼睛👀",
            "深呼吸，放松身心🧘",
            "保持良好的坐姿，保护颈椎💺",
            "喝杯茶，休息一下☕",
            "伸展一下四肢，促进血液循环✨",
            "记得吃午餐/晚餐哦🍽️",
            "休息一下，提高工作效率⚡",
            "窗外看看，调节视力🌳"
        ]
        
        # 主窗口设置为不可见
        self.root = tk.Tk()
        self.root.withdraw()
        
        # 设置默认参数
        self.show_interval = 0.2  # 0.2秒显示一次
        self.display_time = 10000  # 默认显示10秒
        self.is_running = False
        self.max_tips = 50  # 最多弹窗数量
        self.current_tips_count = 0  # 当前弹窗计数
        
        # 启动定时显示
        self.start_tips_service()
        
        # 启动主循环
        self.root.mainloop()
    
    def create_tip_window(self):
        """创建提示窗口"""
        # 检查是否达到最大弹窗数量
        if self.current_tips_count >= self.max_tips:
            print(f"已达到最大弹窗数量 {self.max_tips}")
            self.is_running = False
            return
        
        # 增加计数
        self.current_tips_count += 1
        print(f"创建第 {self.current_tips_count} 个弹窗")
        
        # 随机选择一条提示语
        tip_text = random.choice(self.tips_list)
        
        # 创建新窗口
        tip_window = tk.Toplevel(self.root)
        tip_window.overrideredirect(True)  # 无边框窗口
        
        # 生成随机背景色
        bg_color = self._get_random_color()
        tip_window.configure(bg=bg_color)
        tip_window.attributes('-alpha', 1.0)
        
        # 创建标签
        label = tk.Label(
            tip_window,
            text=tip_text,
            font=('微软雅黑', 12, 'bold'),
            bg=bg_color,
            fg='#000000',
            padx=20,
            pady=15,
            wraplength=300
        )
        label.pack()
        
        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 设置一个合理的窗口大小（不依赖update_idletasks）
        window_width = 320
        window_height = 80
        
        # 确保位置计算正确，窗口完全在屏幕内
        x = random.randint(0, screen_width - window_width)
        y = random.randint(0, screen_height - window_height)
        
        # 直接设置geometry，包含大小和位置
        tip_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # 添加鼠标悬停效果
        def on_enter(event):
            tip_window.configure(bg='#e0e0e0')
            label.configure(bg='#e0e0e0')
        
        def on_leave(event):
            tip_window.configure(bg='#f0f0f0')
            label.configure(bg='#f0f0f0')
        
        tip_window.bind('<Enter>', on_enter)
        tip_window.bind('<Leave>', on_leave)
        
        # 添加点击关闭功能
        def on_click(event):
            tip_window.destroy()
        
        tip_window.bind('<Button-1>', on_click)
        
        # 设置窗口为最顶层，确保能显示在其他窗口上方
        tip_window.attributes('-topmost', True)
        
        # 刷新窗口，确保显示
        tip_window.update()
        
        # 设置自动关闭
        tip_window.after(self.display_time, lambda: tip_window.destroy())
    
    def _get_random_color(self):
        """生成随机但美观的背景色"""
        # 预定义一些美观的颜色
        colors = [
            '#FF9AA2', '#FFB7B2', '#FFDAC1', '#E2F0CB', '#B5EAD7',
            '#C7CEEA', '#E0BBE4', '#95DED9', '#FEC8D8', '#FDCBF1',
            '#FFAFCC', '#A2D2FF', '#BDE0FE', '#CDB4DB', '#FFC8DD'
        ]
        return random.choice(colors)
    
    def tips_timer(self):
        """定时显示提示的线程函数"""
        while self.is_running and self.current_tips_count < self.max_tips:
            # 在主线程中创建窗口
            self.root.after(0, self.create_tip_window)
            # 短暂暂停，确保主循环有时间处理事件
            time.sleep(self.show_interval)
    
    def start_tips_service(self):
        """启动提示服务"""
        if not self.is_running:
            self.is_running = True
            self.current_tips_count = 0  # 重置计数
            print(f"桌面提示服务已启动，每{self.show_interval}秒显示一次提示，最多显示{self.max_tips}个")
            # 立即显示一次提示
            self.create_tip_window()
            # 创建并启动定时线程
            self.timer_thread = threading.Thread(target=self.tips_timer, daemon=True)
            self.timer_thread.start()

if __name__ == "__main__":
    app = DesktopTips()