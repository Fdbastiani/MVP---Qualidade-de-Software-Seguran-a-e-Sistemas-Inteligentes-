document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('stroke-form');
    const predictBtn = document.getElementById('predict-btn');
    const resetBtn = document.getElementById('reset-btn');
    const resultCard = document.getElementById('result-card');
    const riskMessage = document.querySelector('.risk-message');
    const riskBadge = document.querySelector('.risk-badge');
    const loading = document.getElementById('loading');

    const API_URL = 'http://localhost:5000/api/predict';

    resetBtn.addEventListener('click', function() {
        form.reset();
        resultCard.classList.add('hidden');
        loading.classList.add('hidden');
    });

    function getFormData() {
        return {
            gender: document.getElementById('gender').value,
            age: parseFloat(document.getElementById('age').value),
            hypertension: parseInt(document.getElementById('hypertension').value),
            heart_disease: parseInt(document.getElementById('heart_disease').value),
            ever_married: document.getElementById('ever_married').value,
            work_type: document.getElementById('work_type').value,
            residence_type: document.getElementById('residence_type').value,
            avg_glucose_level: parseFloat(document.getElementById('avg_glucose_level').value),
            bmi: document.getElementById('bmi').value ? parseFloat(document.getElementById('bmi').value) : null,
            smoking_status: document.getElementById('smoking_status').value
        };
    }

    function validateData(data) {
        if (!data.gender) return 'Selecione o gênero';
        if (!data.age || isNaN(data.age)) return 'Idade é obrigatória';
        if (data.age < 0 || data.age > 120) return 'Idade deve estar entre 0 e 120 anos';
        if (!data.ever_married) return 'Selecione se já foi ou é casado(a)';
        if (!data.work_type) return 'Selecione o tipo de trabalho';
        if (!data.residence_type) return 'Selecione o tipo de residência';
        if (!data.avg_glucose_level || isNaN(data.avg_glucose_level)) return 'Glicose média é obrigatória';
        if (data.avg_glucose_level < 0 || data.avg_glucose_level > 300) return 'Glicose média deve estar entre 0 e 300 mg/dL';
        if (data.bmi !== null && (data.bmi < 0 || data.bmi > 80)) return 'IMC deve estar entre 0 e 80 kg/m²';
        if (!data.smoking_status) return 'Selecione o status de fumante';
        return null;
    }

    function displayResult(prediction) {
        if (prediction === 1) {
            riskMessage.textContent = 'ALTO RISCO DE AVC ⚠️';
            riskBadge.className = 'risk-badge high';
            riskBadge.textContent = 'Alto Risco';
        } else {
            riskMessage.textContent = 'BAIXO RISCO DE AVC ✅';
            riskBadge.className = 'risk-badge low';
            riskBadge.textContent = 'Baixo Risco';
        }
        resultCard.classList.remove('hidden');
    }

    async function makePrediction() {
        const data = getFormData();
        const validationError = validateData(data);
        
        if (validationError) {
            alert(validationError);
            return;
        }
        
        loading.classList.remove('hidden');
        resultCard.classList.add('hidden');
        
        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (result.success) {
                displayResult(result.prediction);
            } else {
                alert('Erro na previsão: ' + (result.error || 'Erro desconhecido'));
            }
        } catch (error) {
            console.error('Erro:', error);
            alert('Erro ao conectar com o servidor.');
        } finally {
            loading.classList.add('hidden');
        }
    }

    predictBtn.addEventListener('click', makePrediction);
    
    form.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            makePrediction();
        }
    });
});