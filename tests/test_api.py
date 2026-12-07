def test_raiz_informa_servico_online(client):
    resposta = client.get('/')
    assert resposta.status_code == 200
    dados = resposta.get_json()
    assert dados['servico'] == 'OpsTrack API'
    assert dados['status'] == 'online'


def test_raiz_contem_mensagem(client):
    resposta = client.get('/')
    dados = resposta.get_json()
    assert 'mensagem' in dados
    assert 'operacional' in dados['mensagem'].lower()


def test_status_retorna_ok(client):
    resposta = client.get('/status')
    assert resposta.status_code == 200
    assert resposta.get_json() == {'status': 'ok'}


def test_status_retorna_content_type_json(client):
    resposta = client.get('/status')
    assert resposta.content_type.startswith('application/json')


def test_tickets_retorna_lista_com_id_e_titulo(client):
    resposta = client.get('/tickets')
    assert resposta.status_code == 200
    dados = resposta.get_json()
    assert len(dados['tickets']) == 2
    assert 'id' in dados['tickets'][0]
    assert 'titulo' in dados['tickets'][0]


def test_usuarios_retorna_dois_usuarios(client):
    resposta = client.get('/usuarios')
    assert resposta.status_code == 200
    assert len(resposta.get_json()['usuarios']) == 2


def test_usuarios_possuem_id_e_nome(client):
    resposta = client.get('/usuarios')
    usuarios = resposta.get_json()['usuarios']
    for usuario in usuarios:
        assert 'id' in usuario
        assert 'nome' in usuario


def test_version_retorna_versao(client):
    resposta = client.get('/version')
    assert resposta.status_code == 200
    assert resposta.get_json() == {'versao': '0.1.0'}


def test_rota_inexistente_retorna_404(client):
    resposta = client.get('/nao-existe')
    assert resposta.status_code == 404
