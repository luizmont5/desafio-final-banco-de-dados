-- =============================================
-- SCRIPT SQL COMPLETO - SISTEMA VELOZCAR
-- Concessionária de Aluguel de Veículos
-- =============================================

-- Criar o banco de dados
CREATE DATABASE IF NOT EXISTS velozcar_db;
USE velozcar_db;

-- =============================================
-- CRIAÇÃO DAS TABELAS
-- =============================================

-- Tabela CLIENTE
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

-- Tabela FUNCIONARIO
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

-- Tabela VEICULO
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

-- Tabela CONTRATO_ALUGUEL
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

-- Tabela PAGAMENTO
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

-- Tabela MANUTENCAO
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
-- INSERÇÃO DE DADOS - CLIENTES (10 registros)
-- =============================================

INSERT INTO CLIENTE (nome_completo, cpf, telefone, email, endereco, data_nascimento, cnh_numero, cnh_validade) VALUES
('João Silva Santos', '123.456.789-01', '(11) 99999-1111', 'joao.silva@email.com', 'Rua das Flores, 123 - São Paulo/SP', '1985-03-15', 'CNH123456789', '2025-03-15'),
('Maria Oliveira Costa', '234.567.890-12', '(11) 99999-2222', 'maria.oliveira@email.com', 'Av. Paulista, 456 - São Paulo/SP', '1990-07-22', 'CNH234567890', '2026-07-22'),
('Pedro Almeida Souza', '345.678.901-23', '(11) 99999-3333', 'pedro.almeida@email.com', 'Rua Augusta, 789 - São Paulo/SP', '1988-11-08', 'CNH345678901', '2025-11-08'),
('Ana Paula Ferreira', '456.789.012-34', '(11) 99999-4444', 'ana.ferreira@email.com', 'Rua Oscar Freire, 321 - São Paulo/SP', '1992-01-30', 'CNH456789012', '2027-01-30'),
('Carlos Eduardo Lima', '567.890.123-45', '(11) 99999-5555', 'carlos.lima@email.com', 'Av. Faria Lima, 654 - São Paulo/SP', '1987-05-18', 'CNH567890123', '2025-05-18'),
('Fernanda Rodrigues', '678.901.234-56', '(11) 99999-6666', 'fernanda.rodrigues@email.com', 'Rua Haddock Lobo, 987 - São Paulo/SP', '1991-09-12', 'CNH678901234', '2026-09-12'),
('Roberto Carlos Silva', '789.012.345-67', '(11) 99999-7777', 'roberto.silva@email.com', 'Rua Bela Cintra, 147 - São Paulo/SP', '1986-12-03', 'CNH789012345', '2025-12-03'),
('Juliana Mendes', '890.123.456-78', '(11) 99999-8888', 'juliana.mendes@email.com', 'Av. Rebouças, 258 - São Paulo/SP', '1993-04-25', 'CNH890123456', '2027-04-25'),
('Marcos Antonio Costa', '901.234.567-89', '(11) 99999-9999', 'marcos.costa@email.com', 'Rua da Consolação, 369 - São Paulo/SP', '1989-08-14', 'CNH901234567', '2026-08-14'),
('Patricia Santos', '012.345.678-90', '(11) 99999-0000', 'patricia.santos@email.com', 'Rua Pamplona, 741 - São Paulo/SP', '1994-06-07', 'CNH012345678', '2027-06-07');

-- =============================================
-- INSERÇÃO DE DADOS - FUNCIONÁRIOS (10 registros)
-- =============================================

INSERT INTO FUNCIONARIO (nome_completo, cpf, telefone, email, cargo, salario, data_admissao) VALUES
('Carlos Alberto Silva', '111.222.333-44', '(11) 88888-1111', 'carlos.silva@velozcar.com', 'Gerente Geral', 8500.00, '2020-01-15'),
('Ana Beatriz Santos', '222.333.444-55', '(11) 88888-2222', 'ana.santos@velozcar.com', 'Supervisora de Vendas', 6500.00, '2021-03-10'),
('Roberto Lima', '333.444.555-66', '(11) 88888-3333', 'roberto.lima@velozcar.com', 'Vendedor', 4200.00, '2022-05-20'),
('Maria Fernanda Costa', '444.555.666-77', '(11) 88888-4444', 'maria.costa@velozcar.com', 'Vendedora', 4200.00, '2022-07-08'),
('João Pedro Oliveira', '555.666.777-88', '(11) 88888-5555', 'joao.oliveira@velozcar.com', 'Mecânico Chefe', 5500.00, '2020-11-12'),
('Fernanda Almeida', '666.777.888-99', '(11) 88888-6666', 'fernanda.almeida@velozcar.com', 'Mecânica', 4800.00, '2021-09-25'),
('Paulo Roberto Souza', '777.888.999-00', '(11) 88888-7777', 'paulo.souza@velozcar.com', 'Mecânico', 4500.00, '2022-02-14'),
('Lucia Mendes', '888.999.000-11', '(11) 88888-8888', 'lucia.mendes@velozcar.com', 'Atendente', 3500.00, '2023-01-10'),
('Antonio Carlos Ferreira', '999.000.111-22', '(11) 88888-9999', 'antonio.ferreira@velozcar.com', 'Atendente', 3500.00, '2023-03-05'),
('Sandra Regina Lima', '000.111.222-33', '(11) 88888-0000', 'sandra.lima@velozcar.com', 'Contadora', 6000.00, '2021-06-18');

-- =============================================
-- INSERÇÃO DE DADOS - VEÍCULOS (10 registros)
-- =============================================

INSERT INTO VEICULO (placa, modelo, marca, ano_fabricacao, cor, quilometragem, valor_diaria) VALUES
('ABC-1234', 'Civic', 'Honda', 2022, 'Branco', 15000, 120.00),
('DEF-5678', 'Corolla', 'Toyota', 2023, 'Prata', 8000, 130.00),
('GHI-9012', 'HB20', 'Hyundai', 2021, 'Azul', 25000, 100.00),
('JKL-3456', 'Onix', 'Chevrolet', 2022, 'Vermelho', 18000, 95.00),
('MNO-7890', 'Argo', 'Fiat', 2023, 'Preto', 5000, 110.00),
('PQR-2468', 'Ka', 'Ford', 2021, 'Branco', 30000, 85.00),
('STU-1357', 'Versa', 'Nissan', 2022, 'Cinza', 22000, 105.00),
('VWX-9753', 'Cruze', 'Chevrolet', 2023, 'Prata', 12000, 125.00),
('YZA-8642', 'Fit', 'Honda', 2021, 'Verde', 35000, 90.00),
('BCD-1928', 'Sentra', 'Nissan', 2022, 'Preto', 20000, 115.00);

-- =============================================
-- INSERÇÃO DE DADOS - CONTRATOS DE ALUGUEL (10 registros)
-- =============================================

INSERT INTO CONTRATO_ALUGUEL (cod_cliente, cod_funcionario, cod_veiculo, data_inicio, data_fim, valor_total, status_contrato, observacoes, quilometragem_inicial, quilometragem_final) VALUES
(1, 3, 1, '2024-01-15', '2024-01-20', 600.00, 'FINALIZADO', 'Cliente pontual, veículo devolvido em perfeito estado', 15000, 15200),
(2, 4, 2, '2024-02-10', '2024-02-15', 650.00, 'FINALIZADO', 'Aluguel para viagem de negócios', 8000, 8250),
(3, 3, 3, '2024-03-05', '2024-03-12', 700.00, 'FINALIZADO', 'Cliente fiel, já alugou outras vezes', 25000, 25350),
(4, 4, 4, '2024-04-20', '2024-04-25', 475.00, 'FINALIZADO', 'Aluguel para fim de semana', 18000, 18180),
(5, 3, 5, '2024-05-10', '2024-05-17', 770.00, 'FINALIZADO', 'Veículo novo, cliente satisfeito', 5000, 5200),
(6, 4, 6, '2024-06-15', '2024-06-20', 425.00, 'FINALIZADO', 'Aluguel econômico', 30000, 30150),
(7, 3, 7, '2024-07-08', '2024-07-15', 735.00, 'FINALIZADO', 'Cliente corporativo', 22000, 22280),
(8, 4, 8, '2024-08-12', '2024-08-19', 875.00, 'FINALIZADO', 'Veículo premium', 12000, 12250),
(9, 3, 9, '2024-09-20', '2024-09-25', 450.00, 'FINALIZADO', 'Aluguel para turismo', 35000, 35120),
(10, 4, 10, '2024-10-05', '2024-10-12', 805.00, 'ATIVO', 'Contrato em andamento', 20000, NULL);

-- =============================================
-- INSERÇÃO DE DADOS - PAGAMENTOS (10 registros)
-- =============================================

INSERT INTO PAGAMENTO (cod_contrato, valor_pago, data_pagamento, forma_pagamento, status_pagamento, numero_transacao, observacoes) VALUES
(1, 600.00, '2024-01-15', 'CARTAO_CREDITO', 'PAGO', 'TXN001234567', 'Pagamento à vista'),
(2, 650.00, '2024-02-10', 'PIX', 'PAGO', 'PIX987654321', 'Transferência instantânea'),
(3, 700.00, '2024-03-05', 'CARTAO_DEBITO', 'PAGO', 'TXN002345678', 'Débito automático'),
(4, 475.00, '2024-04-20', 'DINHEIRO', 'PAGO', 'CASH001', 'Pagamento em espécie'),
(5, 770.00, '2024-05-10', 'CARTAO_CREDITO', 'PAGO', 'TXN003456789', 'Cartão de crédito'),
(6, 425.00, '2024-06-15', 'PIX', 'PAGO', 'PIX876543210', 'PIX realizado'),
(7, 735.00, '2024-07-08', 'TRANSFERENCIA', 'PAGO', 'TRF123456789', 'Transferência bancária'),
(8, 875.00, '2024-08-12', 'CARTAO_CREDITO', 'PAGO', 'TXN004567890', 'Cartão premium'),
(9, 450.00, '2024-09-20', 'CARTAO_DEBITO', 'PAGO', 'TXN005678901', 'Débito direto'),
(10, 400.00, '2024-10-05', 'PIX', 'PAGO', 'PIX765432109', 'Entrada do contrato'),
(10, 405.00, '2024-10-12', 'PIX', 'PENDENTE', 'PIX654321098', 'Saldo restante');

-- =============================================
-- INSERÇÃO DE DADOS - MANUTENÇÕES (10 registros)
-- =============================================

INSERT INTO MANUTENCAO (cod_veiculo, cod_funcionario, tipo_manutencao, data_manutencao, custo_manutencao, descricao_servico, quilometragem_manutencao, proxima_manutencao) VALUES
(1, 5, 'Revisão Preventiva', '2024-01-10', 350.00, 'Troca de óleo, filtros e verificação geral', 15000, '2024-07-10'),
(2, 6, 'Revisão Preventiva', '2024-02-05', 380.00, 'Manutenção preventiva completa', 8000, '2024-08-05'),
(3, 5, 'Reparo de Freios', '2024-03-01', 450.00, 'Troca de pastilhas e discos de freio', 25000, '2024-09-01'),
(4, 7, 'Troca de Pneus', '2024-04-15', 600.00, 'Substituição de 4 pneus', 18000, '2024-10-15'),
(5, 6, 'Revisão Preventiva', '2024-05-08', 320.00, 'Manutenção preventiva', 5000, '2024-11-08'),
(6, 5, 'Reparo de Motor', '2024-06-12', 800.00, 'Correção de problema no motor', 30000, '2024-12-12'),
(7, 7, 'Troca de Bateria', '2024-07-05', 280.00, 'Substituição da bateria', 22000, '2025-01-05'),
(8, 6, 'Revisão Preventiva', '2024-08-10', 400.00, 'Manutenção completa', 12000, '2025-02-10'),
(9, 5, 'Reparo de Ar Condicionado', '2024-09-18', 350.00, 'Correção do sistema de ar', 35000, '2025-03-18'),
(10, 7, 'Revisão Preventiva', '2024-10-02', 300.00, 'Manutenção preventiva', 20000, '2025-04-02');

-- =============================================
-- ATUALIZAÇÕES (UPDATE) RELEVANTES
-- =============================================

-- Atualização 1: Aumentar salário dos funcionários em 5%
UPDATE FUNCIONARIO 
SET salario = salario * 1.05 
WHERE status_ativo = TRUE;

-- Atualização 2: Atualizar quilometragem final do contrato ativo
UPDATE CONTRATO_ALUGUEL 
SET quilometragem_final = quilometragem_inicial + 150 
WHERE cod_contrato = 10 AND status_contrato = 'ATIVO';

-- =============================================
-- CONSULTAS SQL COM AGREGAÇÕES E JOINS
-- =============================================

-- Consulta 1: Relatório de Receita por Funcionário (com agregação e JOIN)
SELECT 
    f.nome_completo AS funcionario,
    f.cargo,
    COUNT(c.cod_contrato) AS total_contratos,
    SUM(c.valor_total) AS receita_total,
    AVG(c.valor_total) AS ticket_medio
FROM FUNCIONARIO f
INNER JOIN CONTRATO_ALUGUEL c ON f.cod_funcionario = c.cod_funcionario
WHERE f.status_ativo = TRUE
GROUP BY f.cod_funcionario, f.nome_completo, f.cargo
ORDER BY receita_total DESC;

-- Consulta 2: Análise de Veículos Mais Lucrativos (com agregação e JOIN)
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    COUNT(c.cod_contrato) AS total_alugueis,
    SUM(c.valor_total) AS receita_total,
    AVG(c.valor_total) AS valor_medio_aluguel,
    MAX(c.data_fim) AS ultimo_aluguel
FROM VEICULO v
LEFT JOIN CONTRATO_ALUGUEL c ON v.cod_veiculo = c.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca
ORDER BY receita_total DESC;

-- Consulta 3: Relatório de Manutenções por Veículo (com agregação e JOIN)
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    COUNT(m.cod_manutencao) AS total_manutencoes,
    SUM(m.custo_manutencao) AS custo_total_manutencao,
    AVG(m.custo_manutencao) AS custo_medio_manutencao,
    MAX(m.data_manutencao) AS ultima_manutencao
FROM VEICULO v
LEFT JOIN MANUTENCAO m ON v.cod_veiculo = m.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca
ORDER BY custo_total_manutencao DESC;

-- Consulta 4: Análise de Pagamentos por Forma (com agregação)
SELECT 
    forma_pagamento,
    COUNT(*) AS total_pagamentos,
    SUM(valor_pago) AS valor_total_pago,
    AVG(valor_pago) AS valor_medio_pagamento,
    COUNT(CASE WHEN status_pagamento = 'PAGO' THEN 1 END) AS pagamentos_realizados,
    COUNT(CASE WHEN status_pagamento = 'PENDENTE' THEN 1 END) AS pagamentos_pendentes
FROM PAGAMENTO
GROUP BY forma_pagamento
ORDER BY valor_total_pago DESC;

-- Consulta 5: Relatório de Clientes Mais Ativos (com agregação e JOIN)
SELECT 
    c.nome_completo AS cliente,
    c.email,
    COUNT(ca.cod_contrato) AS total_contratos,
    SUM(ca.valor_total) AS valor_total_gasto,
    AVG(ca.valor_total) AS ticket_medio,
    MAX(ca.data_fim) AS ultimo_aluguel
FROM CLIENTE c
LEFT JOIN CONTRATO_ALUGUEL ca ON c.cod_cliente = ca.cod_cliente
WHERE c.status_ativo = TRUE
GROUP BY c.cod_cliente, c.nome_completo, c.email
ORDER BY total_contratos DESC, valor_total_gasto DESC;

-- Consulta 6: Análise de Performance por Mês (com agregação e JOIN)
SELECT 
    MONTH(ca.data_inicio) AS mes,
    YEAR(ca.data_inicio) AS ano,
    COUNT(ca.cod_contrato) AS total_contratos,
    SUM(ca.valor_total) AS receita_mensal,
    AVG(ca.valor_total) AS ticket_medio_mensal,
    COUNT(DISTINCT ca.cod_cliente) AS clientes_unicos
FROM CONTRATO_ALUGUEL ca
WHERE ca.status_contrato = 'FINALIZADO'
GROUP BY YEAR(ca.data_inicio), MONTH(ca.data_inicio)
ORDER BY ano DESC, mes DESC;

-- Consulta 7: Relatório de Funcionários e Suas Manutenções (com agregação e JOIN)
SELECT 
    f.nome_completo AS funcionario,
    f.cargo,
    COUNT(m.cod_manutencao) AS total_manutencoes_realizadas,
    SUM(m.custo_manutencao) AS custo_total_manutencoes,
    AVG(m.custo_manutencao) AS custo_medio_manutencao,
    MAX(m.data_manutencao) AS ultima_manutencao
FROM FUNCIONARIO f
LEFT JOIN MANUTENCAO m ON f.cod_funcionario = m.cod_funcionario
WHERE f.status_ativo = TRUE
GROUP BY f.cod_funcionario, f.nome_completo, f.cargo
ORDER BY total_manutencoes_realizadas DESC;

-- Consulta 8: Análise de Contratos por Status (com agregação)
SELECT 
    status_contrato,
    COUNT(*) AS total_contratos,
    SUM(valor_total) AS valor_total_contratos,
    AVG(valor_total) AS valor_medio_contrato,
    MIN(data_inicio) AS primeiro_contrato,
    MAX(data_inicio) AS ultimo_contrato
FROM CONTRATO_ALUGUEL
GROUP BY status_contrato
ORDER BY total_contratos DESC;

-- =============================================
-- CONSULTAS COMPLEXAS COM MÚLTIPLOS JOINS
-- =============================================

-- Consulta 9: Relatório Completo de Contratos (com múltiplos JOINs)
SELECT 
    ca.cod_contrato,
    c.nome_completo AS cliente,
    f.nome_completo AS funcionario_responsavel,
    v.placa,
    v.modelo,
    v.marca,
    ca.data_inicio,
    ca.data_fim,
    ca.valor_total,
    ca.status_contrato,
    p.forma_pagamento,
    p.status_pagamento AS status_pagamento_contrato
FROM CONTRATO_ALUGUEL ca
INNER JOIN CLIENTE c ON ca.cod_cliente = c.cod_cliente
INNER JOIN FUNCIONARIO f ON ca.cod_funcionario = f.cod_funcionario
INNER JOIN VEICULO v ON ca.cod_veiculo = v.cod_veiculo
LEFT JOIN PAGAMENTO p ON ca.cod_contrato = p.cod_contrato
ORDER BY ca.data_inicio DESC;

-- Consulta 10: Análise de Rentabilidade por Veículo (com múltiplos JOINs)
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    v.valor_diaria,
    COUNT(ca.cod_contrato) AS total_alugueis,
    SUM(ca.valor_total) AS receita_total,
    SUM(m.custo_manutencao) AS custo_total_manutencao,
    (SUM(ca.valor_total) - COALESCE(SUM(m.custo_manutencao), 0)) AS lucro_liquido,
    ROUND(((SUM(ca.valor_total) - COALESCE(SUM(m.custo_manutencao), 0)) / SUM(ca.valor_total)) * 100, 2) AS margem_lucro_percentual
FROM VEICULO v
LEFT JOIN CONTRATO_ALUGUEL ca ON v.cod_veiculo = ca.cod_veiculo
LEFT JOIN MANUTENCAO m ON v.cod_veiculo = m.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca, v.valor_diaria
ORDER BY lucro_liquido DESC;

-- =============================================
-- FIM DO SCRIPT
-- =============================================
