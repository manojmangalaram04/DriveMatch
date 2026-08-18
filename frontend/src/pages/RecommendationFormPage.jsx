import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import FieldWrapper from '../components/form/FieldWrapper.jsx'
import ChoiceGroup from '../components/form/ChoiceGroup.jsx'
import MultiChoiceGroup from '../components/form/MultiChoiceGroup.jsx'
import RangeInput from '../components/form/RangeInput.jsx'
import LoadingSpinner from '../components/LoadingSpinner.jsx'
import ErrorBanner from '../components/ErrorBanner.jsx'
import { getMeta, getRecommendations } from '../api/carService.js'
import { useRecommendation } from '../context/RecommendationContext.jsx'

const PRIORITY_OPTIONS = ['Low', 'Medium', 'High']
const USAGE_OPTIONS = ['City', 'Highway', 'Mixed']

const initialForm = {
  budget_min: '8',
  budget_max: '14',
  condition_type: 'New',
  fuel_type: 'Petrol',
  transmission: 'Automatic',
  body_type: ['SUV'],
  usage_type: 'Mixed',
  family_size: 4,
  monthly_running_km: 1000,
  annual_running_km: 12000,
  preferred_brands: [],
  safety_priority: 'Medium',
  boot_space_priority: 'Medium',
  performance_priority: 'Medium',
  mileage_priority: 'Medium',
}

function SectionCard({ title, description, children }) {
  return (
    <div className="rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
      <h3 className="font-display text-base font-semibold text-white">{title}</h3>
      {description && <p className="mt-1 text-sm text-slate-500">{description}</p>}
      <div className="mt-5 space-y-5">{children}</div>
    </div>
  )
}

export default function RecommendationFormPage() {
  const navigate = useNavigate()
  const { setResults } = useRecommendation()

  const [meta, setMeta] = useState(null)
  const [metaError, setMetaError] = useState(null)
  const [metaLoading, setMetaLoading] = useState(true)

  const [form, setForm] = useState(initialForm)
  const [errors, setErrors] = useState({})
  const [submitting, setSubmitting] = useState(false)
  const [submitError, setSubmitError] = useState(null)

  const loadMeta = () => {
    setMetaLoading(true)
    setMetaError(null)
    getMeta()
      .then((data) => setMeta(data))
      .catch((err) => setMetaError(err.message))
      .finally(() => setMetaLoading(false))
  }

  useEffect(() => {
    loadMeta()
  }, [])

  const update = (field, value) => {
    setForm((f) => ({ ...f, [field]: value }))
    setErrors((e) => ({ ...e, [field]: undefined }))
  }

  const validate = () => {
    const e = {}
    const min = parseFloat(form.budget_min)
    const max = parseFloat(form.budget_max)
    if (!form.budget_min || isNaN(min) || min <= 0) e.budget_min = 'Enter a valid minimum budget'
    if (!form.budget_max || isNaN(max) || max <= 0) e.budget_max = 'Enter a valid maximum budget'
    if (!e.budget_min && !e.budget_max && min > max) e.budget_max = 'Maximum must be greater than minimum'
    if (!form.body_type.length) e.body_type = 'Select at least one body type'
    if (!form.family_size || form.family_size < 1 || form.family_size > 9) e.family_size = 'Enter a family size between 1 and 9'
    if (form.monthly_running_km === '' || isNaN(form.monthly_running_km) || form.monthly_running_km < 0)
      e.monthly_running_km = 'Enter your typical monthly running (km)'
    if (form.annual_running_km === '' || isNaN(form.annual_running_km) || form.annual_running_km < 0)
      e.annual_running_km = 'Enter your typical annual running (km)'
    setErrors(e)
    return Object.keys(e).length === 0
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    if (!validate()) {
      document.getElementById('form-top')?.scrollIntoView({ behavior: 'smooth' })
      return
    }
    setSubmitting(true)
    setSubmitError(null)
    try {
      const payload = {
        ...form,
        budget_min: parseFloat(form.budget_min),
        budget_max: parseFloat(form.budget_max),
        family_size: parseInt(form.family_size, 10),
        monthly_running_km: parseFloat(form.monthly_running_km),
        annual_running_km: parseFloat(form.annual_running_km),
      }
      const data = await getRecommendations(payload)
      setResults({ preferences: payload, ...data })
      navigate('/results')
    } catch (err) {
      setSubmitError(err.message)
    } finally {
      setSubmitting(false)
    }
  }

  if (metaLoading) return <LoadingSpinner label="Loading form options..." />

  return (
    <div id="form-top" className="mx-auto max-w-3xl px-6 py-14">
      <h1 className="font-display text-3xl font-bold text-white">Tell us how you drive</h1>
      <p className="mt-2 text-slate-400">The more specific you are, the sharper your Top 5 will be.</p>

      {metaError && <div className="mt-6"><ErrorBanner message={`Couldn't load form options: ${metaError}`} onRetry={loadMeta} /></div>}
      {submitError && <div className="mt-6"><ErrorBanner message={submitError} /></div>}

      <form onSubmit={handleSubmit} className="mt-8 space-y-6" noValidate>
        <SectionCard title="Budget & condition" description="Ex-showroom price range, in ₹ Lakhs.">
          <FieldWrapper label="Budget range" error={errors.budget_min || errors.budget_max}>
            <RangeInput
              minValue={form.budget_min}
              maxValue={form.budget_max}
              onMinChange={(v) => update('budget_min', v)}
              onMaxChange={(v) => update('budget_max', v)}
            />
          </FieldWrapper>
          <FieldWrapper label="New or Used">
            <ChoiceGroup options={meta?.condition_types || ['New', 'Used']} value={form.condition_type} onChange={(v) => update('condition_type', v)} columns={2} />
          </FieldWrapper>
        </SectionCard>

        <SectionCard title="Powertrain">
          <FieldWrapper label="Fuel type">
            <ChoiceGroup options={meta?.fuel_types || []} value={form.fuel_type} onChange={(v) => update('fuel_type', v)} columns={5} />
          </FieldWrapper>
          <FieldWrapper label="Transmission">
            <ChoiceGroup options={meta?.transmissions || []} value={form.transmission} onChange={(v) => update('transmission', v)} columns={5} />
          </FieldWrapper>
        </SectionCard>

        <SectionCard title="Body & space" error={errors.body_type}>
          <FieldWrapper label="Body type" hint="Select one or more" error={errors.body_type}>
            <MultiChoiceGroup options={meta?.body_types || []} value={form.body_type} onChange={(v) => update('body_type', v)} columns={5} />
          </FieldWrapper>
          <FieldWrapper label="Boot space priority">
            <ChoiceGroup options={PRIORITY_OPTIONS} value={form.boot_space_priority} onChange={(v) => update('boot_space_priority', v)} columns={3} />
          </FieldWrapper>
        </SectionCard>

        <SectionCard title="How you use it">
          <FieldWrapper label="City / highway usage">
            <ChoiceGroup options={USAGE_OPTIONS} value={form.usage_type} onChange={(v) => update('usage_type', v)} columns={3} />
          </FieldWrapper>
          <div className="grid gap-5 sm:grid-cols-3">
            <FieldWrapper label="Family size" error={errors.family_size}>
              <input
                type="number" min="1" max="9" value={form.family_size}
                onChange={(e) => update('family_size', e.target.value)}
                className="w-full rounded-lg border border-graphite-600 bg-graphite-800 px-3 py-2.5 text-sm text-white outline-none focus:border-dial-blue"
              />
            </FieldWrapper>
            <FieldWrapper label="Monthly running (km)" error={errors.monthly_running_km}>
              <input
                type="number" min="0" value={form.monthly_running_km}
                onChange={(e) => update('monthly_running_km', e.target.value)}
                className="w-full rounded-lg border border-graphite-600 bg-graphite-800 px-3 py-2.5 text-sm text-white outline-none focus:border-dial-blue"
              />
            </FieldWrapper>
            <FieldWrapper label="Annual running (km)" error={errors.annual_running_km}>
              <input
                type="number" min="0" value={form.annual_running_km}
                onChange={(e) => update('annual_running_km', e.target.value)}
                className="w-full rounded-lg border border-graphite-600 bg-graphite-800 px-3 py-2.5 text-sm text-white outline-none focus:border-dial-blue"
              />
            </FieldWrapper>
          </div>
        </SectionCard>

        <SectionCard title="Brand preference" description="Optional — leave blank to consider all brands.">
          <MultiChoiceGroup options={meta?.brands || []} value={form.preferred_brands} onChange={(v) => update('preferred_brands', v)} columns={4} />
        </SectionCard>

        <SectionCard title="Your priorities" description="This is what drives your personalized ranking.">
          <FieldWrapper label="Safety priority">
            <ChoiceGroup options={PRIORITY_OPTIONS} value={form.safety_priority} onChange={(v) => update('safety_priority', v)} columns={3} />
          </FieldWrapper>
          <FieldWrapper label="Performance preference">
            <ChoiceGroup options={PRIORITY_OPTIONS} value={form.performance_priority} onChange={(v) => update('performance_priority', v)} columns={3} />
          </FieldWrapper>
          <FieldWrapper label="Mileage priority">
            <ChoiceGroup options={PRIORITY_OPTIONS} value={form.mileage_priority} onChange={(v) => update('mileage_priority', v)} columns={3} />
          </FieldWrapper>
        </SectionCard>

        <button
          type="submit"
          disabled={submitting}
          className="w-full rounded-xl bg-dial-amber py-3.5 font-display text-sm font-bold text-graphite-950 transition-transform hover:scale-[1.01] hover:shadow-glow disabled:cursor-not-allowed disabled:opacity-60"
        >
          {submitting ? 'Finding your matches...' : 'Show my Top 5 matches'}
        </button>
      </form>
    </div>
  )
}
