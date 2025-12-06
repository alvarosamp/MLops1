# Usando a imagem base do Jenkins LTS
FROM jenkins/jenkins:lts

# Mudar para root para instalar Docker
USER root

# Instalar Docker CLI (método atualizado para 2025)
RUN apt-get update && \
    apt-get install -y \
        apt-transport-https \
        ca-certificates \
        curl \
        gnupg \
        lsb-release && \
    # Adicionar chave GPG oficial do Docker (método novo sem apt-key)
    install -m 0755 -d /etc/apt/keyrings && \
    curl -fsSL https://download.docker.com/linux/debian/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg && \
    chmod a+r /etc/apt/keyrings/docker.gpg && \
    # Adicionar repositório Docker
    echo \
      "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/debian \
      $(lsb_release -cs) stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null && \
    # Instalar Docker CLI e Compose
    apt-get update && \
    apt-get install -y docker-ce-cli docker-compose-plugin && \
    # Limpar cache para reduzir tamanho da imagem
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Criar grupo docker e adicionar usuário jenkins
RUN groupadd -f docker && \
    usermod -aG docker jenkins

# Instalar plugins úteis do Jenkins
RUN jenkins-plugin-cli --plugins \
    docker-workflow \
    docker-plugin \
    git \
    workflow-aggregator \
    pipeline-stage-view

# Voltar para o usuário jenkins
USER jenkins

# Expor porta do Jenkins
EXPOSE 8080

# Expor porta para agentes Jenkins
EXPOSE 50000