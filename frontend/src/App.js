import React, { useState, useEffect } from 'react';
import { Layout, Menu, Card, Row, Col, Statistic, Table, Button, Input, Select, message, Spin } from 'antd';
import { 
  DashboardOutlined, 
  SearchOutlined, 
  MessageOutlined, 
  BarChartOutlined,
  UserOutlined,
  RobotOutlined
} from '@ant-design/icons';
import axios from 'axios';
import './App.css';

const { Header, Sider, Content } = Layout;
const { Option } = Select;

function App() {
  const [collapsed, setCollapsed] = useState(false);
  const [currentPage, setCurrentPage] = useState('dashboard');
  const [dashboardData, setDashboardData] = useState({});
  const [loading, setLoading] = useState(false);
  const [searchResults, setSearchResults] = useState({});
  const [searchKeywords, setSearchKeywords] = useState('');
  const [selectedPlatforms, setSelectedPlatforms] = useState(['facebook', 'forum', 'qna']);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      const response = await axios.get('/analytics/dashboard');
      setDashboardData(response.data.data);
    } catch (error) {
      message.error('Error cargando datos del dashboard');
    } finally {
      setLoading(false);
    }
  };

  const searchAudiences = async () => {
    if (!searchKeywords.trim()) {
      message.warning('Por favor ingresa palabras clave para buscar');
      return;
    }

    try {
      setLoading(true);
      const response = await axios.post('/search/audiences', {
        keywords: searchKeywords.split(',').map(k => k.trim()),
        platforms: selectedPlatforms,
        min_members: 5000
      });
      setSearchResults(response.data.results);
      message.success(`Se encontraron ${response.data.total_found} resultados`);
    } catch (error) {
      message.error('Error en la búsqueda de audiencias');
    } finally {
      setLoading(false);
    }
  };

  const menuItems = [
    {
      key: 'dashboard',
      icon: <DashboardOutlined />,
      label: 'Dashboard',
    },
    {
      key: 'search',
      icon: <SearchOutlined />,
      label: 'Búsqueda de Audiencias',
    },
    {
      key: 'leads',
      icon: <UserOutlined />,
      label: 'Gestión de Leads',
    },
    {
      key: 'content',
      icon: <MessageOutlined />,
      label: 'Generación de Contenido',
    },
    {
      key: 'chatbot',
      icon: <RobotOutlined />,
      label: 'Chatbot',
    },
    {
      key: 'analytics',
      icon: <BarChartOutlined />,
      label: 'Analíticas',
    },
  ];

  const renderDashboard = () => (
    <div>
      <h2>Dashboard Principal</h2>
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total de Leads"
              value={dashboardData.total_leads || 0}
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Leads Calientes"
              value={dashboardData.hot_leads || 0}
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Tasa de Conversión"
              value={((dashboardData.conversion_rate || 0) * 100).toFixed(1)}
              suffix="%"
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Campañas Activas"
              value={dashboardData.active_campaigns || 0}
              valueStyle={{ color: '#722ed1' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Row gutter={16}>
        <Col span={8}>
          <Card title="Plataformas Monitoreadas">
            <Statistic value={dashboardData.platforms_monitored || 0} />
          </Card>
        </Col>
        <Col span={8}>
          <Card title="Comunidades Rastreadas">
            <Statistic value={dashboardData.communities_tracked || 0} />
          </Card>
        </Col>
        <Col span={8}>
          <Card title="Mensajes Procesados Hoy">
            <Statistic value={dashboardData.messages_processed_today || 0} />
          </Card>
        </Col>
      </Row>
    </div>
  );

  const renderSearch = () => (
    <div>
      <h2>Búsqueda de Audiencias</h2>
      <Card style={{ marginBottom: 24 }}>
        <Row gutter={16} align="middle">
          <Col span={8}>
            <Input
              placeholder="Palabras clave (separadas por comas)"
              value={searchKeywords}
              onChange={(e) => setSearchKeywords(e.target.value)}
              onPressEnter={searchAudiences}
            />
          </Col>
          <Col span={8}>
            <Select
              mode="multiple"
              placeholder="Seleccionar plataformas"
              value={selectedPlatforms}
              onChange={setSelectedPlatforms}
              style={{ width: '100%' }}
            >
              <Option value="facebook">Facebook</Option>
              <Option value="forum">Foros</Option>
              <Option value="qna">Q&A</Option>
            </Select>
          </Col>
          <Col span={4}>
            <Button type="primary" onClick={searchAudiences} loading={loading}>
              Buscar
            </Button>
          </Col>
        </Row>
      </Card>

      {Object.keys(searchResults).length > 0 && (
        <div>
          {Object.entries(searchResults).map(([platform, results]) => (
            <Card key={platform} title={`Resultados de ${platform.toUpperCase()}`} style={{ marginBottom: 16 }}>
              <Table
                dataSource={results}
                columns={[
                  {
                    title: 'Nombre',
                    dataIndex: 'name',
                    key: 'name',
                  },
                  {
                    title: 'Miembros',
                    dataIndex: 'members',
                    key: 'members',
                    render: (value) => value?.toLocaleString() || 'N/A',
                  },
                  {
                    title: 'Engagement',
                    dataIndex: 'engagement_rate',
                    key: 'engagement_rate',
                    render: (value) => `${((value || 0) * 100).toFixed(2)}%`,
                  },
                  {
                    title: 'Score',
                    dataIndex: 'score',
                    key: 'score',
                    render: (value) => (
                      <span style={{ 
                        color: value >= 80 ? '#52c41a' : value >= 60 ? '#faad14' : '#f5222d' 
                      }}>
                        {value || 0}
                      </span>
                    ),
                  },
                ]}
                pagination={{ pageSize: 5 }}
                size="small"
              />
            </Card>
          ))}
        </div>
      )}
    </div>
  );

  const renderContent = () => {
    switch (currentPage) {
      case 'dashboard':
        return renderDashboard();
      case 'search':
        return renderSearch();
      case 'leads':
        return <div><h2>Gestión de Leads</h2><p>Funcionalidad en desarrollo...</p></div>;
      case 'content':
        return <div><h2>Generación de Contenido</h2><p>Funcionalidad en desarrollo...</p></div>;
      case 'chatbot':
        return <div><h2>Chatbot</h2><p>Funcionalidad en desarrollo...</p></div>;
      case 'analytics':
        return <div><h2>Analíticas</h2><p>Funcionalidad en desarrollo...</p></div>;
      default:
        return renderDashboard();
    }
  };

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider collapsible collapsed={collapsed} onCollapse={setCollapsed}>
        <div className="logo" style={{ 
          height: 32, 
          margin: 16, 
          background: 'rgba(255, 255, 255, 0.3)',
          borderRadius: 6,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'white',
          fontWeight: 'bold'
        }}>
          {collapsed ? 'SAI' : 'Social AI Manager'}
        </div>
        <Menu
          theme="dark"
          defaultSelectedKeys={['dashboard']}
          mode="inline"
          items={menuItems}
          onClick={({ key }) => setCurrentPage(key)}
        />
      </Sider>
      <Layout className="site-layout">
        <Header className="site-layout-background" style={{ padding: 0, background: '#fff' }}>
          <div style={{ 
            padding: '0 24px', 
            display: 'flex', 
            alignItems: 'center', 
            justifyContent: 'space-between' 
          }}>
            <h1 style={{ margin: 0 }}>Social AI Manager v2.0</h1>
            <Button onClick={loadDashboardData} loading={loading}>
              Actualizar
            </Button>
          </div>
        </Header>
        <Content style={{ margin: '24px 16px', padding: 24, background: '#fff' }}>
          <Spin spinning={loading}>
            {renderContent()}
          </Spin>
        </Content>
      </Layout>
    </Layout>
  );
}

export default App;

