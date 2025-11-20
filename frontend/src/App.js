//  this is the main app for frontend
import React, { useState } from 'react';
import QueryInput from './components/QueryInput';
import Summary from './components/Summary';
import Chart from './components/Chart';
import Table from './components/Table';
import axios from 'axios';

function App() {
  const [data, setData] = useState(null);
  const handleQuery = async (query, useLLM) => {
    try {
      const response = await axios.post('http://localhost:8000/api/process-query/', { query, use_llm: useLLM });
      setData(response.data);
    } catch (error) {
      console.error('Error:', error);
    }
  };
  return (
    <div className="container mt-5">
      <h1>Real Estate Analysis Chatbot</h1>
      <QueryInput onSubmit={handleQuery} />
      {data && (
        <>
          <Summary text={data.summary} />
          <Chart data={data.chart_data} />
          <Table data={data.table_data} />
        </>
      )}
    </div>
  );
}
export default App;
