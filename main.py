import json
import requests

def load_volunteers():
    """从data.json加载志愿者数据，实现数据持久化（程序启动时读取）"""
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("未找到data.json文件，初始化空志愿者列表")
        return []
    except json.JSONDecodeError:
        print("data.json文件格式错误，已初始化空志愿者列表")
        return []
    except Exception as e:
        print(f"加载数据失败：{str(e)}，已初始化空志愿者列表")
        return []

def save_volunteers(volunteers):
    """将志愿者数据写入data.json，确保添加后数据不丢失"""
    try:
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(volunteers, f, ensure_ascii=False, indent=4)
        print("数据已成功保存到data.json")
    except IOError as e:
        print(f"保存数据失败（文件读写错误）：{str(e)}")
    except Exception as e:
        print(f"保存数据失败（未知错误）：{str(e)}")

def get_hitokoto():
    """调用一言API获取每日一句，处理网络错误"""
    try:
        response = requests.get("https://v1.hitokoto.cn/", timeout=5)
        response.raise_for_status()  # 触发HTTP错误（如404、500）
        hitokoto_data = response.json()
        print(f"\n今日志愿者寄语：\n{hitokoto_data['hitokoto']}")
        if hitokoto_data.get("from"):
            print(f"—— 来源：{hitokoto_data['from']}")
    except requests.exceptions.RequestException as e:
        print("\n获取每日一句失败，请检查网络连接或稍后重试")
    except Exception as e:
        print(f"\n获取每日一句出错：{str(e)}")

def display_all(volunteers):
    """显示所有志愿者信息"""
    if not volunteers:
        print("\n当前暂无志愿者信息")
        return
    print("\n所有志愿者信息：")
    for idx, volunteer in enumerate(volunteers, 1):
        print(f"{idx}. 学号：{volunteer['id']} | 姓名：{volunteer['name']} | 志愿时长：{volunteer['hours']}小时")

def query_volunteer(volunteers):
    """查询指定志愿者的时长"""
    try:
        name = input("\n请输入要查询的志愿者姓名：").strip()
        if not name:
            print("姓名不能为空，请重新输入")
            return
        found = False
        for volunteer in volunteers:
            if volunteer["name"] == name:
                print(f"\n找到志愿者：{name}")
                print(f"   学号：{volunteer['id']} | 志愿时长：{volunteer['hours']}小时")
                found = True
                break
        if not found:
            print(f"\n未找到名为「{name}」的志愿者")
    except (EOFError, KeyboardInterrupt):
        print("\n输入操作被取消，返回主菜单")

def add_volunteer(volunteers):
    """添加新志愿者，并自动保存数据"""
    try:
        print("\n添加新志愿者：")
        id = input("请输入学号：").strip()
        name = input("请输入姓名：").strip()
        if not id or not name:
            print("学号和姓名不能为空，请重新操作")
            return
        try:
            hours = int(input("请输入志愿时长（小时）：").strip())
            if hours < 0:
                raise ValueError("时长不能为负数")
        except ValueError as e:
            print(f"志愿时长输入错误：{str(e)}，请输入非负整数")
            return
        # 检查学号是否重复
        for volunteer in volunteers:
            if volunteer["id"] == id:
                print(f"学号「{id}」已存在，请勿重复添加")
                return
        # 添加志愿者并保存
        new_volunteer = {"id": id, "name": name, "hours": hours}
        volunteers.append(new_volunteer)
        print(f"\n已成功添加志愿者：{name}（学号：{id}，时长：{hours}小时）")
        save_volunteers(volunteers)
    except (EOFError, KeyboardInterrupt):
        print("\n输入操作被取消，返回主菜单")

     
def get_user_choice():
    """安全地获取用户输入"""
    try:
        return input("请输入您的选择（1/2/3/6/4）：").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n检测到输入异常，程序将退出")
        return "4"  # 返回退出选项
    except Exception as e:
        print(f"\n输入错误：{str(e)}")
        return ""

def main():
    """主函数：程序入口和菜单逻辑"""
    # 启动时加载数据（实现“记忆”功能）
    volunteers = load_volunteers()
    print("\n志愿者信息管理系统（V2.0）启动成功！")
    # 主菜单循环（单个print语句实现换行，保留所有文字）
    while True:
        print("""
==============================
          菜单选项
1. 显示所有志愿者信息
2. 查询指定志愿者时长
3. 添加新志愿者信息
6. 获取每日志愿者寄语
4. 退出系统
==============================
        """)
        choice = get_user_choice()
        # 菜单逻辑处理
        if choice == "1":
            display_all(volunteers)
        elif choice == "2":
            query_volunteer(volunteers)
        elif choice == "3":
            add_volunteer(volunteers)
        elif choice == "6":
            get_hitokoto()
        elif choice == "4":
            print("\n感谢使用，再见！")
            break
        else:
            print("\n输入错误，请选择菜单中的有效选项（1/2/3/6/4）")

if __name__ == "__main__":
    main()