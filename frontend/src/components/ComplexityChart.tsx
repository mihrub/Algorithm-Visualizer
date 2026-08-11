import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Legend } from 'recharts'

interface ComplexityChartProps {
  data: { size: number; empirical: number; theoretical: number }[]
  title: string
}

export default function ComplexityChart({ data, title }: ComplexityChartProps) {
  return (
    <div className="w-full h-full flex flex-col p-1">
      <div className="flex items-center justify-between mb-2">
        <h4 className="text-chalk-muted text-[11px] font-mono font-medium uppercase tracking-wider">{title}</h4>
      </div>
      <div className="w-full flex-1 min-h-[220px]">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 10, right: 25, left: 15, bottom: 25 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(233,237,241,0.06)" vertical={false} />
            <XAxis 
              dataKey="size" 
              stroke="rgba(233,237,241,0.3)" 
              fontSize={10} 
              tickLine={false} 
              axisLine={false}
              fontFamily="'JetBrains Mono', monospace"
              dy={5}
              label={{ 
                value: 'Input Size (n)', 
                position: 'bottom', 
                offset: 8, 
                style: { fill: 'rgba(233,237,241,0.5)', fontSize: 10, fontFamily: "'IBM Plex Sans', sans-serif" } 
              }}
            />
            <YAxis 
              stroke="rgba(233,237,241,0.3)" 
              fontSize={10} 
              tickLine={false} 
              axisLine={false}
              fontFamily="'JetBrains Mono', monospace"
              dx={-5}
              label={{ 
                value: 'Operations', 
                angle: -90, 
                position: 'insideLeft', 
                offset: -5, 
                style: { fill: 'rgba(233,237,241,0.5)', fontSize: 10, fontFamily: "'IBM Plex Sans', sans-serif" } 
              }}
            />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: 'var(--panel)', 
                border: '1px solid var(--border)', 
                borderRadius: 'var(--radius-md)',
                fontFamily: "'JetBrains Mono', monospace",
                fontSize: 11
              }}
              itemStyle={{ color: 'var(--chalk)' }}
              labelStyle={{ color: 'var(--chalk-muted)', fontSize: 10 }}
            />
            <Legend 
              verticalAlign="top"
              align="right"
              wrapperStyle={{ fontSize: 11, fontFamily: "'IBM Plex Sans', sans-serif", paddingBottom: 8 }}
            />
            {/* Measured line in Chalk */}
            <Line 
              type="monotone" 
              dataKey="empirical" 
              name="Measured" 
              stroke="var(--chalk)" 
              strokeWidth={2} 
              dot={{ r: 3.5, fill: 'var(--chalk)' }} 
              activeDot={{ r: 5 }} 
            />
            {/* Theoretical curve in Signal Teal */}
            <Line 
              type="monotone" 
              dataKey="theoretical" 
              name="Theoretical" 
              stroke="var(--signal-teal)" 
              strokeWidth={2} 
              strokeDasharray="4 4" 
              dot={{ r: 2.5, fill: 'var(--signal-teal)' }} 
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}
