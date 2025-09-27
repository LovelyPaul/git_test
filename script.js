// Git 연습 프로젝트 JavaScript 파일

document.addEventListener('DOMContentLoaded', function() {
    console.log('Git 연습 프로젝트가 로드되었습니다!');
    
    // 버튼 클릭 이벤트
    const clickBtn = document.getElementById('clickBtn');
    if (clickBtn) {
        clickBtn.addEventListener('click', function() {
            alert('안녕하세요! Git 연습을 시작해보세요!');
            console.log('버튼이 클릭되었습니다.');
        });
    }
    
    // 네비게이션 스무스 스크롤
    const navLinks = document.querySelectorAll('nav a[href^="#"]');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // 현재 시간 표시 함수
    function displayCurrentTime() {
        const now = new Date();
        const timeString = now.toLocaleString('ko-KR');
        console.log('현재 시간:', timeString);
    }
    
    // 5초마다 시간 업데이트
    setInterval(displayCurrentTime, 5000);
    
    // 페이지 로드 시 시간 표시
    displayCurrentTime();
});

// Git 관련 유틸리티 함수들
const GitUtils = {
    // Git 명령어 목록
    commands: [
        'git init - 저장소 초기화',
        'git add . - 모든 파일 스테이징',
        'git commit -m "메시지" - 커밋 생성',
        'git status - 상태 확인',
        'git log - 커밋 히스토리 보기',
        'git branch - 브랜치 목록',
        'git checkout -b 브랜치명 - 새 브랜치 생성',
        'git merge 브랜치명 - 브랜치 병합',
        'git push - 원격 저장소에 푸시',
        'git pull - 원격 저장소에서 풀'
    ],
    
    // 랜덤 Git 명령어 표시
    showRandomCommand: function() {
        const randomIndex = Math.floor(Math.random() * this.commands.length);
        const command = this.commands[randomIndex];
        console.log('💡 Git 팁:', command);
        return command;
    }
};

// 페이지 로드 시 랜덤 Git 명령어 표시
setTimeout(() => {
    GitUtils.showRandomCommand();
}, 2000);
