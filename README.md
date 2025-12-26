# Focus Tracker Database Schema

## 1. 개요

본 문서는 **Focus Tracker** 서비스에서 사용하는 데이터베이스 스키마를 설명한다.
데이터베이스는 MySQL 8.0을 사용하며,
사용자 관리, 루틴 관리, 집중 세션 기록 및 통계 처리를 목적으로 설계되었다.

모든 테이블은 **정규화된 구조**를 기본으로 하되,
서비스 확장과 조회 성능을 고려하여 설계하였다.

---

## 2. 전체 테이블 구성

```text
users
 ├── routines
 │    └── study_sessions
 │         └── focus_logs
```

* 사용자(`users`)를 기준으로 모든 데이터가 연결됨
* 루틴 단위로 집중 세션을 관리
* 세션 단위로 세부 집중 기록을 저장

---

## 3. 테이블 상세 설계

### 3.1 users

사용자 계정 정보를 저장하는 테이블이다.

| 컬럼명           | 타입           | 설명               |
| ------------- | ------------ | ---------------- |
| id            | BIGINT       | 사용자 고유 ID (PK)   |
| email         | VARCHAR(255) | 사용자 이메일 (유니크)    |
| password_hash | VARCHAR(255) | 암호화된 비밀번호        |
| nickname      | VARCHAR(50)  | 사용자 닉네임          |
| role          | ENUM         | USER / ADMIN     |
| status        | ENUM         | ACTIVE / BLOCKED |
| created_at    | DATETIME     | 계정 생성 시각         |

**설계 특징**

* 이메일 기반 로그인
* 역할(Role) 기반 권한 제어 지원
* 계정 비활성화 처리를 위한 status 컬럼 포함

---

### 3.2 routines

사용자가 생성한 집중 루틴 정보를 저장한다.

| 컬럼명             | 타입           | 설명          |
| --------------- | ------------ | ----------- |
| id              | BIGINT       | 루틴 ID (PK)  |
| user_id         | BIGINT       | 사용자 ID (FK) |
| title           | VARCHAR(100) | 루틴 제목       |
| description     | TEXT         | 루틴 설명       |
| target_per_week | INT          | 주간 목표 횟수    |
| is_active       | BOOLEAN      | 활성화 여부      |
| created_at      | DATETIME     | 생성 시각       |
| updated_at      | DATETIME     | 수정 시각       |

**관계**

* users : routines = 1 : N

---

### 3.3 study_sessions

집중 세션 단위의 기록을 저장하는 테이블이다.

| 컬럼명         | 타입          | 설명                |
| ----------- | ----------- | ----------------- |
| id          | BIGINT      | 세션 ID (PK)        |
| user_id     | BIGINT      | 사용자 ID (FK)       |
| routine_id  | BIGINT      | 루틴 ID (FK)        |
| status      | VARCHAR(20) | STARTED / STOPPED |
| started_at  | DATETIME    | 세션 시작 시각          |
| ended_at    | DATETIME    | 세션 종료 시각          |
| focus_score | INT         | 집중도 점수 (1~5)      |
| note        | TEXT        | 사용자 메모            |
| created_at  | DATETIME    | 생성 시각             |

**설계 특징**

* 동시에 하나의 세션만 진행 가능하도록 로직에서 제어
* 집중 점수는 종료 시 입력

---

### 3.4 focus_logs

집중 상태를 세부적으로 기록하기 위한 테이블이다.
(확장 기능을 고려해 설계)

| 컬럼명         | 타입       | 설명         |
| ----------- | -------- | ---------- |
| id          | BIGINT   | 로그 ID (PK) |
| session_id  | BIGINT   | 세션 ID (FK) |
| focus_level | INT      | 집중 레벨      |
| recorded_at | DATETIME | 기록 시각      |

---

## 4. 테이블 관계 요약

```text
users (1)
 └── routines (N)
       └── study_sessions (N)
             └── focus_logs (N)
```

* 모든 데이터는 사용자 기준으로 추적 가능
* 루틴 단위 통계 및 사용자별 통계 집계에 유리한 구조

---

## 5. 인덱스 및 성능 고려

* users.email : UNIQUE INDEX
* routines.user_id : INDEX
* study_sessions.user_id, routine_id : INDEX
* 시간 기반 조회를 고려한 started_at 인덱스 활용 가능

---

## 6. 트랜잭션 및 무결성

* 모든 FK 관계는 ORM(SQLAlchemy) 레벨에서 관리
* 세션 시작/종료 시 트랜잭션 처리
* 데이터 무결성 유지를 위해 논리 삭제보다 상태값 활용

---

## 7. 설계 의도 정리

* 사용자 중심 데이터 모델
* 통계 기능 확장에 유리한 구조
* 실습 과제이지만 실제 서비스 구조를 고려한 설계

---

## 8. 결론

본 데이터베이스 스키마는
Focus Tracker 서비스의 핵심 기능을 안정적으로 지원하도록 설계되었다.
추후 기능 확장(통계 고도화, 분석 기능 추가 등)에도
유연하게 대응할 수 있는 구조를 목표로 하였다.
