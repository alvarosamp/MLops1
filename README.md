# MLOps01 - Machine Learning Operations Pipeline

Projeto MLOps com Flask API, Random Forest Classifier e CI/CD com Jenkins.

## 📋 Estrutura do Projeto

```
MLops1/
├── Model/
│   ├── train.py                          # Script de treinamento
│   ├── random_forest_iris.pkl           # Modelo treinado
│   └── metrics.json                      # Métricas do modelo
├── Api/
│   ├── app.py                           # Aplicação Flask
│   ├── Dockefile                        # Docker image da API
│   └── requirements.txt                 # Dependências
├── Templates/
│   └── index.html                       # Interface web
├── Testes/
│   └── TesteModelo.py                   # Testes unitários
├── custom_jenkins/
│   └── Dockerfile                       # Jenkins com Docker
├── docker-compose.yaml                  # Orquestração de containers
├── nginx.conf                           # Configuração do reverse proxy
└── requirements.txt                     # Dependências globais
```

## 🚀 Quick Start

### Pré-requisitos
- Docker >= 20.10
- Docker Compose >= 2.0
- Git

### 1. Clonar o repositório

```bash
git clone https://github.com/iQuantC/MLOps01.git
cd MLops1
```

### 2. Iniciar os containers

```bash
# Iniciar todos os serviços
docker compose up -d

# Ver status dos containers
docker compose ps

# Ver logs
docker compose logs -f ml-api
docker compose logs -f jenkins
```

### 3. Acessar os serviços

- **API Flask**: http://localhost:5001 (⚠️ Porta 5001 devido ao AirPlay do macOS na 5000)
- **Jenkins**: http://localhost:8080
- **Health Check**: Disponível via healthcheck do Docker

## 📊 Serviços Docker

### ml-api
- **Porta**: 5001 (5001:5000) - Mapeamento host:container
- **Função**: API Flask com modelo de ML Random Forest
- **Features**: 
  - Predição com nomes de espécies (Setosa, Versicolor, Virginica)
  - Interface web moderna com gradientes e animações
  - Health check automático
- **Healthcheck**: Habilitado (intervalo: 30s)
- **Restart**: unless-stopped

### jenkins
- **Porta**: 8080 (8080:8080) e 50000 (50000:50000)
- **Função**: Servidor CI/CD com Docker integrado
- **Features**:
  - Docker CLI instalado
  - Plugins: docker-workflow, git, pipeline-stage-view
  - Acesso ao Docker socket do host
- **Volumes**: Jenkins home persistente, Docker socket para builds
- **Restart**: unless-stopped

### nginx (OPCIONAL - Comentado por padrão)
- **Porta**: 80 (80:80), 443 (443:443)
- **Função**: Reverse proxy e balanceador de carga
- **Configuração**: nginx.conf
- **Nota**: Descomente no docker-compose.yaml para usar

## 🧪 Testes

### Executar testes localmente

```bash
# Ativar ambiente virtual
source .venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Rodar testes
pytest Testes/TesteModelo.py -v
```

### Executar testes no container

```bash
docker-compose exec ml-api python -m pytest Testes/ -v
```

## 🏋️ Treinar o Modelo

### Localmente

```bash
source .venv/bin/activate
cd Model
python train.py
```

### No container

```bash
docker-compose exec ml-api python Model/train.py
```

## 📈 Métricas do Modelo

O modelo atual apresenta:
- **Validação Cruzada**: 95.00%
- **Acurácia em Teste**: 96.67%
- **Precisão**: 96.97%
- **Recall**: 96.67%
- **F1-Score**: 96.66%

As métricas são salvas em `Model/metrics.json` após cada treinamento.

## 🔧 Configuração

### Variáveis de Ambiente

Criar arquivo `.env`:

```bash
FLASK_ENV=production
FLASK_DEBUG=False
JENKINS_OPTS=--httpPort=8080
```

### Volumes

- `jenkins-home`: Armazena configurações do Jenkins
- `./Model`: Diretório do modelo (read-only na API)
- `./logs`: Logs da aplicação (opcional)

## 🧹 Limpeza

```bash
# Parar todos os containers
docker-compose down

# Remover volumes (limpar dados persistentes)
docker-compose down -v

# Remover imagens também
docker-compose down -v --rmi all
```

## 📝 Pipeline CI/CD (Jenkins)

1. **Build**: Cria imagem Docker
2. **Test**: Executa testes unitários
3. **Deploy**: Inicia containers com docker-compose
4. **Monitor**: Healthcheck automático

## 🔐 Segurança

Para usar HTTPS:

1. Descomente as seções HTTPS em `nginx.conf`
2. Adicione certificados SSL em `./ssl/`
3. Reinicie os containers

## 🐛 Troubleshooting

### Container não inicia

```bash
# Verificar logs
docker-compose logs ml-api

# Verificar status
docker-compose ps

# Reiniciar container
docker-compose restart ml-api
```

### Porta já em uso

```bash
# Alterar portas no docker-compose.yaml
# Exemplo: "5001:5000" ao invés de "5000:5000"
```

### Modelo não encontrado

```bash
# Treinar o modelo
docker-compose exec ml-api python Model/train.py

# Ou localmente
python Model/train.py
```

## 📚 Documentação Adicional

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [scikit-learn Documentation](https://scikit-learn.org/stable/)

## 👥 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT.

## 📞 Suporte

Para problemas ou dúvidas:
- Abra uma issue no GitHub
- Entre em contato com o time de desenvolvimento
