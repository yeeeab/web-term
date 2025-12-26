# Focus Tracker Architecture

## 1. 개요

본 문서는 **Focus Tracker** 서비스의 전체 시스템 아키텍처를 설명한다.
Focus Tracker는 사용자의 집중 루틴과 세션을 관리하고,
집중 기록을 기반으로 통계를 제공하는 웹 서비스이다.

백엔드는 FastAPI 기반으로 구성되었으며,
컨테이너 환경(Docker)을 이용해 서비스 간 의존성을 분리하였다.

---

## 2. 전체 시스템 구조

시스템은 다음과 같은 주요 컴포넌트로 구성된다.

* Client (Web / API Consumer)
* Backend API Server (FastAPI)
* Database (MySQL)
* Cache & Rate Limit (Redis)
* Container Runtime (Docker / Docker Compose)

```text
[ Client ]
    |
    v
[ FastAPI Server ]
    |
    +--> [ MySQL ]
    |
    +--> [ Redis ]
```

---

## 3. Backend 구조

### 3.1 FastAPI 서버

FastAPI를 사용하여 REST API 형태로 백엔드를 구현하였다.
비동기 처리를 지원하여 확장성과 성능을 고려하였다.

* API Prefix: `/api/v1`
* 인증 방식: JWT 기반 인증
* 요청 제한: SlowAPI (Redis 연동)

#### 주요 역할

* 사용자 인증 및 권한 관리
* 루틴 및 세션 CRUD 처리
* 집중 데이터 집계 및 통계 제공

---

### 3.2 프로젝트 디렉토리 구조

```text
src/
 └── app/
     ├── api/
     │   └── v1/
     │       ├── auth.py
     │       ├── users.py
     │       ├── routines.py
     │       ├── sessions.py
     │       ├── stats.py
     │       └── router.py
     ├── core/
     │   ├── config.py
     │   ├── security.py
     │   └── errors.py
     ├── db/
     │   └── session.py
     ├── models/
     │   └── user.py
     ├── schemas/
     │   └── auth.py
     ├── web/
     │   ├── templates/
     │   └── static/
     └── main.py
```

기능별로 디렉토리를 분리하여 유지보수와 확장성을 고려하였다.

---

## 4. Database 설계

### 4.1 MySQL

데이터베이스는 MySQL 8.0을 사용하였다.
사용자, 루틴, 세션, 통계 데이터 등을 영구적으로 저장한다.

#### 주요 테이블

* users
* routines
* study_sessions
* focus_logs

---

### 4.2 ORM (SQLAlchemy)

SQLAlchemy ORM을 사용하여
DB 로직을 객체 지향적으로 관리하였다.

* Session 단위 트랜잭션 관리
* 명확한 모델 정의
* DB 종속성 최소화

---

## 5. Redis 활용

Redis는 다음 용도로 사용된다.

### 5.1 Rate Limiting

SlowAPI와 연동하여
클라이언트 요청 수를 제한한다.

* 기본 제한: 분당 60회
* IP 기반 제한

---

### 5.2 캐시 (확장 고려)

현재는 Rate Limit 용도로만 사용하지만,
추후 통계 데이터 캐싱 용도로 확장 가능하도록 설계하였다.

---

## 6. 인증 및 보안 구조

### 6.1 JWT 인증 흐름

```text
[ Login ]
   ↓
[ Access Token 발급 ]
   ↓
[ API 요청 시 Header 포함 ]
```

* Access Token: API 요청용
* Refresh Token: Access 재발급용

---

### 6.2 보안 처리

* 비밀번호 bcrypt 해싱
* JWT 서명 검증
* Role 기반 접근 제어 (USER / ADMIN)

---

## 7. 배포 구조

### 7.1 Docker 기반 배포

모든 서비스는 Docker 컨테이너로 실행된다.

* FastAPI App Container
* MySQL Container
* Redis Container

Docker Compose를 통해
컨테이너 간 네트워크와 실행 순서를 관리하였다.

---

### 7.2 포트 구성

| 서비스     | 내부 포트 | 외부 포트 |
| ------- | ----- | ----- |
| FastAPI | 3000  | 10031 |
| MySQL   | 3306  | 3306  |
| Redis   | 6379  | 6379  |

---

## 8. 장애 대응 및 안정성

* 컨테이너 재시작 정책 적용 (`restart: always`)
* 헬스체크 기반 서비스 의존성 관리
* 로그 기반 에러 추적 가능

---

## 9. 설계 의도 및 장점

* 기능 단위 분리로 코드 가독성 향상
* 컨테이너 기반 구조로 환경 차이 최소화
* REST API 중심 구조로 확장성 확보

---

## 10. 정리

Focus Tracker는 실제 서비스 환경을 고려하여
확장성과 유지보수를 중심으로 아키텍처를 설계하였다.
과제 요구사항을 충족하면서도,
실무 환경과 유사한 구조를 목표로 구현하였다.
