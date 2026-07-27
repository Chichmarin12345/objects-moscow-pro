import React from 'react'

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="flex flex-col items-center justify-center min-h-screen">
        <div className="bg-white rounded-lg shadow-2xl p-8 max-w-md w-full">
          <div className="text-center">
            <h1 className="text-4xl font-bold text-indigo-600 mb-4">
              🗺️ Объекты Москвы PRO
            </h1>
            <p className="text-gray-600 mb-8">
              Интерактивная карта строительных объектов с ИИ-поиском
            </p>
            
            <div className="space-y-4">
              <div className="bg-indigo-50 p-4 rounded-lg">
                <h2 className="font-semibold text-indigo-700 mb-2">✨ Возможности</h2>
                <ul className="text-sm text-gray-700 space-y-1">
                  <li>🗺️ Интерактивная карта Москвы</li>
                  <li>🏗️ Фильтры по материалам</li>
                  <li>📞 Контакты застройщиков</li>
                  <li>🤖 ИИ-поиск на русском</li>
                </ul>
              </div>

              <div className="bg-green-50 p-4 rounded-lg">
                <h3 className="font-semibold text-green-700 mb-2">🚀 Статус</h3>
                <p className="text-sm text-gray-700">
                  Приложение запущено и готово к разработке!
                </p>
              </div>

              <div className="text-xs text-gray-500 mt-4">
                API доступен на <code className="bg-gray-100 px-2 py-1 rounded">http://localhost:8000</code>
              </div>
            </div>

            <button 
              onClick={() => window.open('http://localhost:8000/docs', '_blank')}
              className="mt-6 w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded-lg transition"
            >
              📚 Открыть API Документацию
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}