<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <img src="./assets/header-light.svg" alt="주상혁 · Java · Spring Boot 백엔드 개발자" width="100%" />
</picture>

Java와 Spring Boot로 백엔드를 만들고 있습니다.<br/>
여러 요청이 한꺼번에 들어올 때 데이터가 어긋나지 않게 처리하는 일, 느린 곳을 직접 재서 고치는 일에 관심이 많습니다.

[Portfolio](https://zuzusnasna.github.io/portfolio/) · [Blog](https://zuzusnasna.github.io/)

<br/>

## Projects

### pAIr
AI 활용 역량을 진단하는 서비스입니다. 4명이 함께 만들었고(2026.11 – 12), 저는 기업 실전 시험과 카메라 감독을 맡았습니다.

- 회차 생성과 초대, 입장, 서버 시각 기준으로 동시에 시작하고 마감 때 자동 제출
- 웹캠과 휴대폰 사진을 GPU 서버로 보내 분석하는 감독 기능
- RunPod 추론 서버를 콘솔에서 켜고 끄는 기능, 증거 사진 보관과 자동 삭제

GPU 1장으로 20명을 20분 동안 감독하는 부하 시험에서 사진 47,994장을 하나도 버리지 않았고, 경고 지연은 p95 0.10초였습니다.

<sub>Java 21, Spring Boot, WebSocket, PostgreSQL, React, TypeScript, Python, ONNX Runtime GPU, RunPod</sub><br/>
[README](https://github.com/zuzusnasna/.github/blob/main/profile/README.md) · [Docs](https://github.com/zuzusnasna/pAIr-docs) · [Backend](https://github.com/zuzusnasna/pAIr-back) · [Frontend](https://github.com/zuzusnasna/pAIr-front) · [Vision](https://github.com/zuzusnasna/pAIr-vision)

### SmartTicketing
영화 예매 서비스입니다. 같은 좌석에 동시에 요청이 몰릴 때를 대비해 회차와 구역 단위로 잠금을 걸었고, 대기 순번은 Redis Sorted Set으로 계산했습니다. 취소표는 Outbox에 기록한 뒤 워커가 비동기로 처리합니다. 상영시간표 조회에서 JDBC 결과 행을 146,400개에서 7,200개로 줄였습니다.

<sub>Java 21, Spring Boot, MySQL, Redis, React, k6, AWS</sub> · [Repository](https://github.com/zuzusnasna/SmartTicketing)

### RealTimeChat
WebSocket(STOMP)으로 만든 채팅 서비스입니다. 서버를 여러 대 띄웠을 때도 메시지가 전달되도록 Redis Pub/Sub을 썼고, Nginx와 Docker로 구성해 k6로 확인했습니다.

<sub>Java 21, Spring Boot, STOMP, Redis Pub/Sub, MySQL, Docker, Nginx, k6</sub> · [Repository](https://github.com/zuzusnasna/RealTimeChat)

### Meet-Up
모임 장소를 정하는 서비스입니다. 방을 만들어 장소 후보에 투표하고, 지도에서 각자의 출발지를 보고, 끝나면 귀가 경로와 정산까지 이어지도록 만들었습니다.

<sub>Java 21, Spring Boot, Spring Security, OAuth2, WebSocket, Redis, Oracle, React, Kakao Maps</sub> · [Repository](https://github.com/zuzusnasna/Meet-Up)

### Equipment Management
공장 장비와 상태 변경 이력을 관리하는 웹 애플리케이션입니다. 장비 수정과 이력 저장을 한 트랜잭션으로 묶어 둘이 어긋나지 않게 했습니다.

<sub>Spring Boot, Spring Data JPA, Oracle, React</sub> · [Repository](https://github.com/zuzusnasna/equipment-management)

### SwingFit
골프 스윙 영상을 분석하는 Android 앱입니다. TensorFlow Lite로 기기 안에서 공을 찾고, GPU를 못 쓰는 기기에서는 CPU로 돌아가게 했습니다.

<sub>Kotlin, Android, TensorFlow Lite, ExoPlayer</sub> · [Repository](https://github.com/zuzusnasna/SwingFit)

<br/>

프로젝트마다 겪은 문제와 측정 과정은 [포트폴리오](https://zuzusnasna.github.io/portfolio/#projects)에 더 자세히 적어 두었습니다.

<br/>

## Tech Stack

**Backend**<br/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/java/java-original.svg" height="34" alt="Java" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/spring/spring-original.svg" height="34" alt="Spring Boot" />&nbsp;
<img src="https://cdn.simpleicons.org/springsecurity/6DB33F" height="34" alt="Spring Security" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/apachekafka/apachekafka-original.svg" height="34" alt="Kafka" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/flyway/flyway-original.svg" height="34" alt="Flyway" /><br/>
<sub>Java 21, Spring Boot, Spring MVC, Spring Security, OAuth 2.0, JWT, Spring Data JPA, MyBatis, JDBC, WebSocket, STOMP, Kafka, Flyway</sub>

**Database**<br/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg" height="34" alt="MySQL" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg" height="34" alt="PostgreSQL" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/oracle/oracle-original.svg" height="34" alt="Oracle" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/redis/redis-original.svg" height="34" alt="Redis" /><br/>
<sub>MySQL, PostgreSQL, Oracle, Redis</sub>

**Frontend**<br/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg" height="34" alt="React" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/typescript/typescript-original.svg" height="34" alt="TypeScript" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" height="34" alt="JavaScript" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vitejs/vitejs-original.svg" height="34" alt="Vite" /><br/>
<sub>React, TypeScript, JavaScript, Vite, HTML, CSS</sub>

**Deploy & Test**<br/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/linux/linux-original.svg" height="34" alt="Linux" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" height="34" alt="Docker" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nginx/nginx-original.svg" height="34" alt="Nginx" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/githubactions/githubactions-original.svg" height="34" alt="GitHub Actions" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/amazonwebservices/amazonwebservices-original.svg" height="34" alt="AWS" />&nbsp;
<img src="https://cdn.simpleicons.org/k6/7D64FF" height="34" alt="k6" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/junit/junit-original.svg" height="34" alt="JUnit" /><br/>
<sub>Linux, Docker, Nginx, GitHub Actions, AWS(EC2, S3), RunPod, JUnit 5, k6, Playwright</sub>

**ML & Mobile**<br/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/android/android-original.svg" height="34" alt="Android" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/kotlin/kotlin-original.svg" height="34" alt="Kotlin" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/tensorflow/tensorflow-original.svg" height="34" alt="TensorFlow Lite" />&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" height="34" alt="Python" /><br/>
<sub>Android, Kotlin, TensorFlow Lite, Python, ONNX Runtime, MediaPipe</sub>

<br/>

## GitHub Activity

<img src="https://streak-stats.demolab.com?user=zuzusnasna&theme=transparent&hide_border=true&ring=5b7a4f&fire=5b7a4f&currStreakLabel=5b7a4f&currStreakNum=7d8a7f&sideNums=7d8a7f&sideLabels=7d8a7f&dates=8a958a&stroke=9aa99a" alt="GitHub contribution streak" />

<img src="./assets/commit-time.svg" alt="Commit time distribution by hour in Korea Standard Time" width="100%" />

<sub>공개 저장소 커밋 시간을 한국 시간 기준으로 모은 그래프입니다. 매주 GitHub Actions로 다시 그립니다.</sub>
