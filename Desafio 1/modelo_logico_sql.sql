-- MODELO LÓGICO - SISTEMA VELOZCAR
-- Script SQL para criação das tabelas relacionais

-- =============================================
-- TABELA: CLIENTE
-- =============================================
CREATE TABLE CLIENTE (
    cod_cliente INT NOT NULL AUTO_INCREMENT,
    nome_completo VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    telefone VARCHAR(15) NOT NULL,
    email VARCHAR(80) NOT NULL UNIQUE,
    endereco VARCHAR(200) NOT NULL,
    data_nascimento DATE NOT NULL,
    cnh_numero VARCHAR(20) NOT NULL UNIQUE,
    cnh_validade DATE NOT NULL,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_ativo BOOLEAN DEFAULT TRUE,
    
    CONSTRAINT PK_CLIENTE PRIMARY KEY (cod_cliente),
    CONSTRAINT CK_CLIENTE_CPF CHECK (LENGTH(cpf) = 14),
    CONSTRAINT CK_CLIENTE_EMAIL CHECK (email LIKE '%@%'),
    CONSTRAINT CK_CLIENTE_CNH_VALIDADE CHECK (cnh_validade > CURDATE())
);

-- =============================================
-- TABELA: FUNCIONARIO
-- =============================================
CREATE TABLE FUNCIONARIO (
    cod_funcionario INT NOT NULL AUTO_INCREMENT,
    nome_completo VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    telefone VARCHAR(15) NOT NULL,
    email VARCHAR(80) NOT NULL UNIQUE,
    cargo VARCHAR(50) NOT NULL,
    salario DECIMAL(10,2) NOT NULL,
    data_admissao DATE NOT NULL,
    status_ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT PK_FUNCIONARIO PRIMARY KEY (cod_funcionario),
    CONSTRAINT CK_FUNCIONARIO_CPF CHECK (LENGTH(cpf) = 14),
    CONSTRAINT CK_FUNCIONARIO_EMAIL CHECK (email LIKE '%@%'),
    CONSTRAINT CK_FUNCIONARIO_SALARIO CHECK (salario > 0),
    CONSTRAINT CK_FUNCIONARIO_DATA_ADMISSAO CHECK (data_admissao <= CURDATE())
);

-- =============================================
-- TABELA: VEICULO
-- =============================================
CREATE TABLE VEICULO (
    cod_veiculo INT NOT NULL AUTO_INCREMENT,
    placa VARCHAR(8) NOT NULL UNIQUE,
    modelo VARCHAR(50) NOT NULL,
    marca VARCHAR(30) NOT NULL,
    ano_fabricacao INT NOT NULL,
    cor VARCHAR(20) NOT NULL,
    quilometragem INT NOT NULL DEFAULT 0,
    valor_diaria DECIMAL(8,2) NOT NULL,
    status_disponivel BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT PK_VEICULO PRIMARY KEY (cod_veiculo),
    CONSTRAINT CK_VEICULO_PLACA CHECK (LENGTH(placa) = 8),
    CONSTRAINT CK_VEICULO_ANO CHECK (ano_fabricacao >= 1990 AND ano_fabricacao <= YEAR(CURDATE())),
    CONSTRAINT CK_VEICULO_QUILOMETRAGEM CHECK (quilometragem >= 0),
    CONSTRAINT CK_VEICULO_VALOR_DIARIA CHECK (valor_diaria > 0)
);

-- =============================================
-- TABELA: CONTRATO_ALUGUEL
-- =============================================
CREATE TABLE CONTRATO_ALUGUEL (
    cod_contrato INT NOT NULL AUTO_INCREMENT,
    cod_cliente INT NOT NULL,
    cod_funcionario INT NOT NULL,
    cod_veiculo INT NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE NOT NULL,
    valor_total DECIMAL(10,2) NOT NULL,
    status_contrato VARCHAR(20) NOT NULL DEFAULT 'ATIVO',
    observacoes TEXT,
    quilometragem_inicial INT NOT NULL,
    quilometragem_final INT,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT PK_CONTRATO_ALUGUEL PRIMARY KEY (cod_contrato),
    CONSTRAINT FK_CONTRATO_CLIENTE FOREIGN KEY (cod_cliente) 
        REFERENCES CLIENTE(cod_cliente) ON DELETE RESTRICT,
    CONSTRAINT FK_CONTRATO_FUNCIONARIO FOREIGN KEY (cod_funcionario) 
        REFERENCES FUNCIONARIO(cod_funcionario) ON DELETE RESTRICT,
    CONSTRAINT FK_CONTRATO_VEICULO FOREIGN KEY (cod_veiculo) 
        REFERENCES VEICULO(cod_veiculo) ON DELETE RESTRICT,
    CONSTRAINT CK_CONTRATO_DATA_FIM CHECK (data_fim > data_inicio),
    CONSTRAINT CK_CONTRATO_VALOR_TOTAL CHECK (valor_total > 0),
    CONSTRAINT CK_CONTRATO_STATUS CHECK (status_contrato IN ('ATIVO', 'FINALIZADO', 'CANCELADO')),
    CONSTRAINT CK_CONTRATO_QUILOMETRAGEM CHECK (quilometragem_inicial >= 0)
);

-- =============================================
-- TABELA: PAGAMENTO
-- =============================================
CREATE TABLE PAGAMENTO (
    cod_pagamento INT NOT NULL AUTO_INCREMENT,
    cod_contrato INT NOT NULL,
    valor_pago DECIMAL(10,2) NOT NULL,
    data_pagamento DATE NOT NULL,
    forma_pagamento VARCHAR(30) NOT NULL,
    status_pagamento VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    numero_transacao VARCHAR(50),
    observacoes TEXT,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT PK_PAGAMENTO PRIMARY KEY (cod_pagamento),
    CONSTRAINT FK_PAGAMENTO_CONTRATO FOREIGN KEY (cod_contrato) 
        REFERENCES CONTRATO_ALUGUEL(cod_contrato) ON DELETE CASCADE,
    CONSTRAINT CK_PAGAMENTO_VALOR CHECK (valor_pago > 0),
    CONSTRAINT CK_PAGAMENTO_FORMA CHECK (forma_pagamento IN ('DINHEIRO', 'CARTAO_CREDITO', 'CARTAO_DEBITO', 'PIX', 'TRANSFERENCIA')),
    CONSTRAINT CK_PAGAMENTO_STATUS CHECK (status_pagamento IN ('PENDENTE', 'PAGO', 'CANCELADO'))
);

-- =============================================
-- TABELA: MANUTENCAO
-- =============================================
CREATE TABLE MANUTENCAO (
    cod_manutencao INT NOT NULL AUTO_INCREMENT,
    cod_veiculo INT NOT NULL,
    cod_funcionario INT NOT NULL,
    tipo_manutencao VARCHAR(50) NOT NULL,
    data_manutencao DATE NOT NULL,
    custo_manutencao DECIMAL(8,2) NOT NULL,
    descricao_servico TEXT NOT NULL,
    quilometragem_manutencao INT NOT NULL,
    proxima_manutencao DATE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT PK_MANUTENCAO PRIMARY KEY (cod_manutencao),
    CONSTRAINT FK_MANUTENCAO_VEICULO FOREIGN KEY (cod_veiculo) 
        REFERENCES VEICULO(cod_veiculo) ON DELETE RESTRICT,
    CONSTRAINT FK_MANUTENCAO_FUNCIONARIO FOREIGN KEY (cod_funcionario) 
        REFERENCES FUNCIONARIO(cod_funcionario) ON DELETE RESTRICT,
    CONSTRAINT CK_MANUTENCAO_CUSTO CHECK (custo_manutencao >= 0),
    CONSTRAINT CK_MANUTENCAO_QUILOMETRAGEM CHECK (quilometragem_manutencao >= 0),
    CONSTRAINT CK_MANUTENCAO_PROXIMA CHECK (proxima_manutencao IS NULL OR proxima_manutencao > data_manutencao)
);

-- =============================================
-- ÍNDICES PARA MELHOR PERFORMANCE
-- =============================================

-- Índices para consultas frequentes
CREATE INDEX IDX_CLIENTE_CPF ON CLIENTE(cpf);
CREATE INDEX IDX_CLIENTE_EMAIL ON CLIENTE(email);
CREATE INDEX IDX_FUNCIONARIO_CPF ON FUNCIONARIO(cpf);
CREATE INDEX IDX_VEICULO_PLACA ON VEICULO(placa);
CREATE INDEX IDX_VEICULO_STATUS ON VEICULO(status_disponivel);
CREATE INDEX IDX_CONTRATO_CLIENTE ON CONTRATO_ALUGUEL(cod_cliente);
CREATE INDEX IDX_CONTRATO_VEICULO ON CONTRATO_ALUGUEL(cod_veiculo);
CREATE INDEX IDX_CONTRATO_STATUS ON CONTRATO_ALUGUEL(status_contrato);
CREATE INDEX IDX_PAGAMENTO_CONTRATO ON PAGAMENTO(cod_contrato);
CREATE INDEX IDX_MANUTENCAO_VEICULO ON MANUTENCAO(cod_veiculo);

-- =============================================
-- COMENTÁRIOS SOBRE O MODELO
-- =============================================

/*
CARACTERÍSTICAS DO MODELO LÓGICO:

1. TIPOS DE DADOS ADEQUADOS:
   - INT: Para códigos e números inteiros
   - VARCHAR: Para textos de tamanho variável
   - DECIMAL: Para valores monetários
   - DATE: Para datas
   - TIMESTAMP: Para data/hora de cadastro
   - BOOLEAN: Para flags verdadeiro/falso
   - TEXT: Para textos longos

2. RESTRIÇÕES IMPLEMENTADAS:
   - NOT NULL: Campos obrigatórios
   - UNIQUE: Campos únicos (CPF, email, placa)
   - CHECK: Validações de negócio
   - FOREIGN KEY: Integridade referencial
   - DEFAULT: Valores padrão

3. CHAVES PRIMÁRIAS:
   - Todas as tabelas têm PK auto-incremento
   - Facilitam a identificação única dos registros

4. CHAVES ESTRANGEIRAS:
   - Mantêm integridade referencial
   - ON DELETE RESTRICT: Impede exclusão se houver referências
   - ON DELETE CASCADE: Exclui registros dependentes

5. ÍNDICES:
   - Melhoram performance de consultas frequentes
   - Campos mais consultados têm índices

6. VALIDAÇÕES DE NEGÓCIO:
   - CPF com 14 caracteres
   - Email com formato válido
   - Datas coerentes
   - Valores positivos
   - Status com valores válidos
*/
