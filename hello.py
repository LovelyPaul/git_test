#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Git 연습 프로젝트 - Python 스크립트
이 파일은 Git 연습을 위한 샘플 Python 스크립트입니다.
"""

import datetime
import random
import sys

def greet_user():
    """사용자에게 인사하는 함수"""
    print("안녕하세요! Git 연습 프로젝트에 오신 것을 환영합니다!")
    print("=" * 50)

def show_git_commands():
    """Git 명령어 목록을 보여주는 함수"""
    commands = [
        "git init - 저장소 초기화",
        "git add . - 모든 파일 스테이징",
        "git commit -m '메시지' - 커밋 생성",
        "git status - 상태 확인",
        "git log - 커밋 히스토리 보기",
        "git branch - 브랜치 목록",
        "git checkout -b 브랜치명 - 새 브랜치 생성",
        "git merge 브랜치명 - 브랜치 병합",
        "git push - 원격 저장소에 푸시",
        "git pull - 원격 저장소에서 풀"
    ]
    
    print("\n📚 Git 명령어 목록:")
    print("-" * 30)
    for i, command in enumerate(commands, 1):
        print(f"{i:2d}. {command}")

def show_current_time():
    """현재 시간을 보여주는 함수"""
    now = datetime.datetime.now()
    print(f"\n🕐 현재 시간: {now.strftime('%Y-%m-%d %H:%M:%S')}")

def random_git_tip():
    """랜덤 Git 팁을 보여주는 함수"""
    tips = [
        "커밋 메시지는 명확하고 간결하게 작성하세요!",
        "작은 단위로 자주 커밋하는 것이 좋습니다.",
        "브랜치를 활용해서 기능별로 개발하세요.",
        "충돌이 발생하면 차근차근 해결해보세요.",
        "git log --oneline으로 간단한 히스토리를 볼 수 있습니다.",
        "git stash로 임시 저장을 할 수 있습니다.",
        "git reset으로 이전 커밋으로 되돌릴 수 있습니다."
    ]
    
    tip = random.choice(tips)
    print(f"\n💡 Git 팁: {tip}")

def main():
    """메인 함수"""
    greet_user()
    show_current_time()
    show_git_commands()
    random_git_tip()
    
    print("\n" + "=" * 50)
    print("Git 연습을 시작해보세요! 🚀")
    
    # 명령행 인수가 있으면 추가 정보 표시
    if len(sys.argv) > 1:
        print(f"\n추가 인수: {sys.argv[1:]}")

if __name__ == "__main__":
    main()
