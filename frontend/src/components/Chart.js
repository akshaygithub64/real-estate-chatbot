import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

function Chart({ data }) {
  // Safety check
  if (!data || data.length === 0) {
    return <p>No chart data available</p>;
  }

  console.log("Chart data:", data); // Debug

  return (
    <div className="mb-4">
      <h3>Price Trend</h3>
      <LineChart width={600} height={300} data={data}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="year" />
        <YAxis />
        <Tooltip />
        <Legend />
        
        {/* Must match your Excel column name */}
        <Line
          type="monotone"
          dataKey="flat - weighted average rate"
          stroke="#8884d8"
        />
      </LineChart>
    </div>
  );
}

export default Chart;
