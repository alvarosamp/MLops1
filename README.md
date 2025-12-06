# MLOps01 - Machine Learning Operations Pipeline

Projeto MLOps com Flask API, Random Forest Classifier e CI/CD com Jenkins.

## ✨ Features

- 🤖 **Modelo Random Forest** otimizado para classificação de Iris (96.67% acurácia)
- 🌸 **API Flask** com interface web moderna e responsiva
- 🐳 **Docker & Docker Compose** para containerização
- 🔄 **Jenkins CI/CD** com Docker integrado
- 🧪 **Testes automatizados** com pytest
- 📊 **Métricas MLOps** (validação cruzada, matriz de confusão, feature importance)
- 🎨 **Interface elegante** com gradientes, animações e emojis
- ⚡ **Health checks** automáticos
- 📝 **Logging** completo de métricas em JSON

## 🎯 Melhorias Implementadas

### Modelo
- ✅ Validação cruzada implementada (5-fold CV)
- ✅ Hiperparâmetros otimizados para evitar overfitting
- ✅ Métricas detalhadas (precision, recall, F1-score)
- ✅ Feature importance tracking
- ✅ Salvamento automático de métricas em JSON

### API
- ✅ Retorna **nome das espécies** (Setosa, Versicolor, Virginica) ao invés de índices
- ✅ Interface web moderna com CSS gradientes e animações
- ✅ Emojis específicos para cada espécie (🌼🌸🌺)
- ✅ Suporte a caminhos absolutos (evita problemas de path)
- ✅ Health check integrado

### DevOps
- ✅ Dockerfile atualizado para 2025 (sem apt-key depreciado)
- ✅ Docker Compose com múltiplos serviços
- ✅ Jenkins com Docker CLI e plugins essenciais
- ✅ Porta ajustada para 5001 (conflito com AirPlay resolvido)
- ✅ Volumes persistentes para Jenkins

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
- Python 3.13 (para desenvolvimento local)
- Git

## 🛠️ Tecnologias Utilizadas

| Categoria | Tecnologia | Versão | Uso |
|-----------|------------|--------|-----|
| **ML Framework** | scikit-learn | latest | Modelo Random Forest |
| **Web Framework** | Flask | latest | API REST |
| **Containerização** | Docker | >= 20.10 | Isolamento de ambiente |
| **Orquestração** | Docker Compose | >= 2.0 | Multi-container setup |
| **CI/CD** | Jenkins | LTS | Pipeline automático |
| **Testing** | pytest | latest | Testes unitários |
| **Reverse Proxy** | Nginx | Alpine | Load balancing (opcional) |
| **Language** | Python | 3.13-slim | Runtime |

### 1. Clonar o repositório

```bash
git clone https://github.com/alvarosamp/MLops1.git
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
docker compose exec ml-api python -m pytest Testes/ -v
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
docker compose exec ml-api python Model/train.py
```

## 📈 Métricas do Modelo

O modelo atual apresenta (após otimizações para evitar overfitting):
- **Validação Cruzada**: 95.00% (±3.33%)
- **Acurácia em Teste**: 96.67%
- **Precisão**: 96.97%
- **Recall**: 96.67%
- **F1-Score**: 96.66%

**Hiperparâmetros otimizados:**
- `n_estimators`: 100
- `max_depth`: 5 (evita overfitting)
- `min_samples_split`: 5
- `min_samples_leaf`: 2

As métricas são salvas em `Model/metrics.json` após cada treinamento, incluindo:
- Timestamp
- Hiperparâmetros utilizados
- Matriz de confusão
- Feature importance
- Métricas de validação cruzada

## 🌸 Usando a API

### Via Interface Web

Acesse http://localhost:5001 e preencha:
- Sepal Length (cm)
- Sepal Width (cm)  
- Petal Length (cm)
- Petal Width (cm)

**Exemplo de valores:**
```
Setosa:      5.1, 3.5, 1.4, 0.2 → 🌼 Setosa
Versicolor:  6.0, 2.7, 5.1, 1.6 → 🌸 Versicolor
Virginica:   7.2, 3.0, 5.8, 1.6 → 🌺 Virginica
```

### Via cURL

```bash
# Predição Setosa
curl -X POST http://localhost:5001/predict \
  -d "sepal_length=5.1&sepal_width=3.5&petal_length=1.4&petal_width=0.2"

# Predição Versicolor
curl -X POST http://localhost:5001/predict \
  -d "sepal_length=6.0&sepal_width=2.7&petal_length=5.1&petal_width=1.6"

# Predição Virginica
curl -X POST http://localhost:5001/predict \
  -d "sepal_length=7.2&sepal_width=3.0&petal_length=5.8&petal_width=1.6"
```

**Resposta:** A API retorna o **nome da espécie** (Setosa, Versicolor, Virginica) ao invés do índice numérico (0, 1, 2).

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
docker compose down

# Remover volumes (limpar dados persistentes)
docker compose down -v

# Remover imagens também
docker compose down -v --rmi all

# Limpar cache do Docker
docker system prune -a
```

## 📝 Pipeline CI/CD (Jenkins)

### Setup Inicial do Jenkins

1. Acesse http://localhost:8080
2. Obtenha a senha inicial:
   ```bash
   docker compose logs jenkins | grep -A 5 "Jenkins initial setup"
   # Ou
   docker compose exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```
3. Instale os plugins sugeridos
4. Crie um usuário admin

### Pipeline Básico

1. **Build**: Cria imagem Docker da aplicação
2. **Test**: Executa testes unitários com pytest
3. **Train**: Treina o modelo e gera métricas
4. **Deploy**: Atualiza containers com docker compose
5. **Monitor**: Health check automático e logs

### Exemplo de Jenkinsfile

```groovy
pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'docker compose build ml-api'
            }
        }
        stage('Test') {
            steps {
                sh 'docker compose run --rm ml-api pytest Testes/ -v'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose up -d'
            }
        }
    }
}
```

## 🔐 Segurança

Para usar HTTPS:

1. Descomente as seções HTTPS em `nginx.conf`
2. Adicione certificados SSL em `./ssl/`
3. Reinicie os containers

## 🐛 Troubleshooting

### Container não inicia

```bash
# Verificar logs
docker compose logs ml-api

# Verificar status
docker compose ps

# Reiniciar container
docker compose restart ml-api

# Rebuild completo
docker compose up -d --build
```

### Porta já em uso

```bash
# Verificar o que está usando a porta
lsof -i :5001

# No macOS, a porta 5000 é usada pelo AirPlay
# Por isso usamos 5001

# Alterar portas no docker-compose.yaml se necessário
# Exemplo: "5002:5000" ao invés de "5001:5000"

# Matar processo na porta (se necessário)
lsof -ti:5001 | xargs kill -9
```

### Modelo não encontrado

```bash
# Verificar se o modelo existe
ls -la Model/Model/random_forest_iris.pkl

# Treinar o modelo localmente
cd Model && python train.py

# Ou no container
docker compose exec ml-api python Model/train.py

# Rebuild se necessário
docker compose up -d --build ml-api
```

### Erro no build do Jenkins

```bash
# Se houver erro com apt-key (depreciado)
# O Dockerfile já foi atualizado para usar o método moderno

# Limpar cache e rebuild
docker compose down
docker system prune -a
docker compose build jenkins --no-cache
docker compose up -d
```

### Problemas com permissões do Docker

```bash
# No macOS, garantir que Docker Desktop está rodando
# Verificar permissões do Docker socket
ls -la /var/run/docker.sock

# Verificar se o grupo docker existe no container
docker compose exec jenkins groups jenkins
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

## � Estatísticas do Projeto

```
Linhas de código Python: ~500
Containers Docker: 2 (ml-api, jenkins)
Testes automatizados: 2 (100% passing)
Acurácia do modelo: 96.67%
Tempo de build: ~90s
Tempo de resposta API: <100ms
```

## 🏆 Recursos Adicionais

- 📖 [Documentação do Iris Dataset](https://scikit-learn.org/stable/auto_examples/datasets/plot_iris_dataset.html)
- 🎓 [Tutorial Random Forest](https://scikit-learn.org/stable/modules/ensemble.html#forest)
- 🐳 [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- 🔄 [Jenkins Pipeline Tutorial](https://www.jenkins.io/doc/book/pipeline/)

## �📞 Suporte

Para problemas ou dúvidas:
- 🐛 Abra uma [issue no GitHub](https://github.com/alvarosamp/MLops1/issues)
- 💬 Entre em contato com o time de desenvolvimento
- 📧 Email: [seu-email]

---

<div align="center">

**Desenvolvido com ❤️ usando Python, Docker e Jenkins**

⭐ Se este projeto foi útil, considere dar uma estrela!

</div>
