#!/usr/bin/env python
"""
Celery 설정 및 연결 테스트 스크립트
"""

import os
import sys
import django
from django.conf import settings

# Django 설정 초기화
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookbok.settings')
django.setup()

def test_celery_setup():
    """Celery 설정 테스트"""
    print("=== Celery 설정 테스트 ===")
    
    try:
        from bookbok.celery import app
        print("✅ Celery 앱 로드 성공")
        print(f"📡 브로커 URL: {app.conf.broker_url}")
        print(f"💾 결과 백엔드: {app.conf.result_backend}")
        
        # 기본 태스크 테스트
        result = app.send_task('celery.ping')
        print(f"🎯 핑 태스크 ID: {result.id}")
        
        return True
    except Exception as e:
        print(f"❌ Celery 설정 오류: {e}")
        return False

def test_redis_connection():
    """Redis 연결 테스트"""
    print("\n=== Redis 연결 테스트 ===")
    
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        
        # 연결 테스트
        result = r.ping()
        if result:
            print("✅ Redis 연결 성공")
            
            # 기본 명령 테스트
            r.set('test_key', 'test_value')
            value = r.get('test_key')
            if value == b'test_value':
                print("✅ Redis 읽기/쓰기 테스트 성공")
                r.delete('test_key')
            
            # 정보 출력
            info = r.info()
            print(f"📊 Redis 버전: {info.get('redis_version', 'Unknown')}")
            print(f"🔗 연결된 클라이언트: {info.get('connected_clients', 0)}")
            
            return True
        else:
            print("❌ Redis 핑 실패")
            return False
            
    except redis.ConnectionError:
        print("❌ Redis 서버에 연결할 수 없습니다")
        print("💡 해결 방법:")
        print("   1. Redis 서버가 실행 중인지 확인")
        print("   2. 포트 6379가 열려있는지 확인")
        print("   3. Docker: docker run -d -p 6379:6379 redis:latest")
        return False
    except Exception as e:
        print(f"❌ Redis 연결 오류: {e}")
        return False

def test_django_setup():
    """Django 설정 테스트"""
    print("\n=== Django 설정 테스트 ===")
    
    try:
        from django.core.management import execute_from_command_line
        
        # 설정 확인
        print(f"✅ Django 버전: {django.get_version()}")
        print(f"📂 프로젝트: {settings.ROOT_URLCONF}")
        print(f"🔧 DEBUG 모드: {settings.DEBUG}")
        
        # Celery 관련 설정 확인
        if hasattr(settings, 'CELERY_BROKER_URL'):
            print(f"🔗 Celery 브로커: {settings.CELERY_BROKER_URL}")
        
        if hasattr(settings, 'CELERY_RESULT_BACKEND'):
            print(f"💾 Celery 백엔드: {settings.CELERY_RESULT_BACKEND}")
        
        return True
    except Exception as e:
        print(f"❌ Django 설정 오류: {e}")
        return False

def test_books_tasks():
    """Books 앱의 태스크 테스트"""
    print("\n=== Books 태스크 테스트 ===")
    
    try:
        from books.tasks import update_book_tags_async
        print("✅ update_book_tags_async 태스크 로드 성공")
        
        from books.tasks import sync_tag_rating_to_recombee_async
        print("✅ sync_tag_rating_to_recombee_async 태스크 로드 성공")
        
        from books.tasks import delete_tag_rating_from_recombee_async
        print("✅ delete_tag_rating_from_recombee_async 태스크 로드 성공")
        
        print("🎯 모든 비동기 태스크가 정상적으로 로드되었습니다")
        return True
        
    except Exception as e:
        print(f"❌ 태스크 로드 오류: {e}")
        return False

def main():
    """메인 테스트 실행"""
    print("🚀 BookBok Celery 환경 테스트 시작")
    print("=" * 50)
    
    results = []
    
    # 각 테스트 실행
    results.append(test_django_setup())
    results.append(test_redis_connection())
    results.append(test_celery_setup())
    results.append(test_books_tasks())
    
    # 결과 요약
    print("\n" + "=" * 50)
    print("📊 테스트 결과 요약")
    print("=" * 50)
    
    passed = sum(results)
    total = len(results)
    
    if passed == total:
        print(f"🎉 모든 테스트 통과! ({passed}/{total})")
        print("\n✅ 다음 단계:")
        print("1. Django 서버 실행: python manage.py runserver")
        print("2. Celery 워커 실행: run_celery.bat")
        print("3. 웹에서 태그 추가 테스트")
    else:
        print(f"⚠️  일부 테스트 실패 ({passed}/{total})")
        print("\n❌ 위의 오류 메시지를 확인하고 문제를 해결하세요")
        
    return passed == total

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 테스트가 중단되었습니다")
    except Exception as e:
        print(f"\n💥 예상치 못한 오류: {e}")
        sys.exit(1) 