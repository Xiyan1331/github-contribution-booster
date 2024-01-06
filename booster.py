import os
import random
from datetime import datetime, timedelta

# 配置
START_DATE = datetime(2024, 1, 5)  # 注册日期
END_DATE = datetime.now()
REPO_PATH = "/home/ubuntu/github-contribution-booster"

def create_commit(date):
    # 每天随机 1 到 5 个 commit
    num_commits = random.randint(1, 5)
    for i in range(num_commits):
        # 随机时间
        hour = random.randint(8, 22)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = date.replace(hour=hour, minute=minute, second=second)
        
        # 格式化时间字符串
        date_str = commit_date.strftime('%Y-%m-%dT%H:%M:%S')
        
        # 写入文件以产生变化
        with open(os.path.join(REPO_PATH, "CONTRIBUTIONS.md"), "a") as f:
            f.write(f"Contribution on {date_str}\n")
        
        # 执行 git commit，使用环境变量设置提交日期
        os.system(f'git add .')
        os.system(f'GIT_AUTHOR_DATE="{date_str}" GIT_COMMITTER_DATE="{date_str}" git commit -m "Contribution update: {date_str}"')

def main():
    os.chdir(REPO_PATH)
    current_date = START_DATE
    while current_date <= END_DATE:
        # 随机跳过一些日期，让贡献看起来更真实（比如周末偶尔休息）
        if random.random() > 0.1:  # 90% 的日期有提交
            create_commit(current_date)
        current_date += timedelta(days=1)
    
    # 最后推送
    os.system('git push -u origin main')

if __name__ == "__main__":
    main()
