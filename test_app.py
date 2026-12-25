import app as module
def test_workflow(tmp_path,monkeypatch):
    monkeypatch.setattr(module,'DB',tmp_path/'test.db')
    client=module.app.test_client()
    assert client.get('/').status_code==200
    assert client.post('/',data={'title':'Example','owner':'Demo','priority':'Normal'}).status_code==302
    assert b'Example' in client.get('/').data
    assert client.post('/update/1',data={'status':module.STATUSES[1]}).status_code==302
    assert client.post('/delete/1').status_code==302
