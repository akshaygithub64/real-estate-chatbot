import React from 'react';
function Table({ data }) {
  if (!data.length) return <p>No data available.</p>;
  const headers = Object.keys(data[0]);
  return (
    <div className="mb-4">
      <h3>Filtered Data</h3>
      <button className="btn btn-secondary mb-2" onClick={() => {
        const csv = [headers, ...data.map(row => headers.map(h => row[h]))].map(row => row.join(',')).join('\n');
        const blob = new Blob([csv], { type: 'text/csv' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'filtered_data.csv';
        a.click();
      }}>Download CSV</button>
      <table className="table table-striped">
        <thead>
          <tr>{headers.map(h => <th key={h}>{h}</th>)}</tr>
        </thead>
        <tbody>
          {data.map((row, i) => (
            <tr key={i}>{headers.map(h => <td key={h}>{row[h]}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
export default Table;