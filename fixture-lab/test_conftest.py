def test_empty_account(empty_account):
    assert empty_account.balance == 0

def test_funded_account(funded_account):
    funded_account.withdraw(500)
    assert funded_account.balance == 500

def test_sample_users(sample_users):
    assert len(sample_users) == 3
    assert sample_users[0]["role"] == "admin"