"""batch_helpers — 인터리브 정렬 + 도메인 식별."""
from batch_helpers import (
    classify_domain,
    interleaved_order,
    make_batches,
)


def test_interleave_round_robin_3_subjects():
    """과목 1·2·3 round-robin: 1_X, 2_X, 3_X, 1_X, ..."""
    subj_topics = {
        1: ["1_1_1", "1_1_2", "1_1_3"],
        2: ["2_1_1", "2_1_2"],
        3: ["3_1_1", "3_1_2", "3_1_3"],
    }
    out = interleaved_order(subj_topics)
    # 첫 3개는 1·2·3 각각
    assert out[:3] == ["1_1_1", "2_1_1", "3_1_1"]
    # 4번째는 1번 과목 다시
    assert out[3] == "1_1_2"
    # 전체 길이 = 합
    assert len(out) == 8


def test_interleave_handles_uneven_subjects():
    """과목 길이 다름 — 짧은 과목 끝나면 나머지로만."""
    subj_topics = {1: ["a", "b", "c", "d"], 2: ["x"], 3: ["y", "z"]}
    out = interleaved_order(subj_topics)
    # a, x, y, b, z, c, d (과목2 1개라 첫 cycle 후 끝, 과목3는 2개)
    assert out[:3] == ["a", "x", "y"]
    assert "d" in out
    assert len(out) == 7


def test_make_batches_default_10():
    topics = [f"t_{i}" for i in range(25)]
    batches = make_batches(topics, size=10)
    assert len(batches) == 3
    assert len(batches[0]) == 10
    assert len(batches[1]) == 10
    assert len(batches[2]) == 5


def test_classify_domain_system():
    assert classify_domain("1_1_1_운영체제_개념") == "system"
    assert classify_domain("1_1_4_쉘_스크립트") == "system"


def test_classify_domain_network():
    assert classify_domain("1_2_1_프로토콜") == "network"
    assert classify_domain("1_2_5_IP_주소_체계") == "network"


def test_classify_domain_database():
    assert classify_domain("3_1_1_데이터베이스_개념") == "database"
    assert classify_domain("3_2_4_인덱스") == "database"


def test_classify_domain_development_default():
    """과목 1의 1_3_*, 2_*, 3_3_* 및 과목 2 전체 = development."""
    assert classify_domain("1_3_2_개발도구_설치") == "development"
    assert classify_domain("2_1_1_설계_모델링_개념") == "development"
    assert classify_domain("2_4_1_보안_취약성_개념") == "development"
    assert classify_domain("3_3_1_프로시저_이해") == "database"  # 3_3은 DB 프로시저


def test_make_batches_rejects_zero_size():
    """size=0 → ValueError (무한 루프 방지)."""
    import pytest
    with pytest.raises(ValueError, match="1 이상"):
        make_batches(["a", "b"], size=0)


def test_domains_constant_matches_classify_outputs():
    """DOMAINS 튜플이 classify_domain의 모든 가능한 출력을 cover."""
    from batch_helpers import DOMAINS
    assert "system" in DOMAINS
    assert "network" in DOMAINS
    assert "development" in DOMAINS
    assert "database" in DOMAINS
    assert len(DOMAINS) == 4
