-- admin 기본 계정 (password: Admin1234)
-- bcrypt hash 예시(환경마다 달라도 OK): 아래 hash는 "Admin1234" 용으로 교체해서 쓰면 됨
INSERT INTO users (email, password_hash, nickname, role, status)
VALUES ('admin@example.com', '$2b$12$u9Xw0o2g4qvQGZQ9o4Hj7Oa6qj0p8dF6j3Kz0H6Q8o3c7zYB9mH6S', 'admin', 'ADMIN', 'ACTIVE')
ON DUPLICATE KEY UPDATE email=email;

-- tags 샘플
INSERT INTO tags (user_id, name)
SELECT id, 'deep-work' FROM users WHERE email='admin@example.com'
ON DUPLICATE KEY UPDATE name=name;
