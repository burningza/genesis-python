import io
from datetime import datetime
from docx import Document
from services.mandates.base import MandateGenerator
from services.mandates.factory import MandateFactory


class EntitySelfCertMandate(MandateGenerator):
    name = 'entity_self_cert'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(io.BytesIO(template_bytes))
        ent = kwargs.get('entity', {})
        addr = kwargs.get('address', {})
        h = MandateGenerator

        def cn(v): return v or ''

        h.set_plain_text_by_tag(doc, 'AccountNumber', cn(ent.get('account_number', '')))
        h.set_plain_text_by_tag(doc, 'RegisteredName', cn(ent.get('registration_name', '')))
        h.set_plain_text_by_tag(doc, 'RegisteredNumber', cn(ent.get('registration_number', '')))
        h.set_plain_text_by_tag(doc, 'RegistrationCountry', cn(ent.get('country_of_registration', 'South Africa')))
        h.set_plain_text_by_tag(doc, 'OrganisationCountry', cn(ent.get('country_of_incorporation', 'South Africa')))

        addr_line = ', '.join(filter(None, [cn(addr.get('line1', '')), cn(addr.get('line2', '')), cn(addr.get('suburb_area', ''))]))
        h.set_plain_text_by_tag(doc, 'RegisteredAddress', addr_line)
        h.set_plain_text_by_tag(doc, 'RegisteredSuburb', cn(addr.get('suburb_area', '')))
        h.set_plain_text_by_tag(doc, 'RegisteredPostalCode', cn(addr.get('postal_code', '')))
        h.set_plain_text_by_tag(doc, 'RegisteredCity', cn(addr.get('town_city', '')))
        h.set_plain_text_by_tag(doc, 'RegisteredCountry', 'South Africa')

        h.set_plain_text_by_tag(doc, 'EntityType', cn(ent.get('registered_type', 'Individual')))

        # Business activity
        h.set_checkbox_by_tag(doc, 'BusinessActiveYES', ent.get('is_business_active', True))
        h.set_checkbox_by_tag(doc, 'BusinessActiveNO', False)
        h.set_plain_text_by_tag(doc, 'IncomeMainSource', cn(ent.get('source_of_income', 'Salary')))
        h.set_checkbox_by_tag(doc, 'InternationalYES', True)
        h.set_checkbox_by_tag(doc, 'InternationalNO', False)
        h.set_checkbox_by_tag(doc, 'OffshoreTaxYES', ent.get('has_offshore_tax', False))
        h.set_checkbox_by_tag(doc, 'OffshoreTaxNO', not ent.get('has_offshore_tax', False))
        h.set_checkbox_by_tag(doc, 'USPersonYES', ent.get('is_us_person', False))
        h.set_checkbox_by_tag(doc, 'USPersonNO', not ent.get('is_us_person', False))
        h.set_plain_text_by_tag(doc, 'USTIN', cn(ent.get('us_tin', '')))

        # NFE type
        h.set_checkbox_by_tag(doc, 'PassiveNFE', ent.get('is_passive_nfe', True))
        h.set_checkbox_by_tag(doc, 'ActiveNFE', ent.get('is_active_nfe', False))
        h.set_checkbox_by_tag(doc, 'FinancialInstitution', ent.get('is_financial_institution', False))

        h.set_plain_text_by_tag(doc, 'GINN', cn(ent.get('ginn', '')))
        h.set_plain_text_by_tag(doc, 'NoGINNComment', cn(ent.get('no_ginn_comment', '')))

        h.set_checkbox_by_tag(doc, 'CorporationRegularyTradedYES', ent.get('is RegularlyTraded', False))
        h.set_checkbox_by_tag(doc, 'CorporationRegularyTradedNO', True)
        h.set_plain_text_by_tag(doc, 'Exchange', cn(ent.get('exchange', '')))
        h.set_plain_text_by_tag(doc, 'ListedEntity', cn(ent.get('listed_entity', '')))

        h.set_checkbox_by_tag(doc, 'NonParticipatingJurisdictionYES', ent.get('non_participating_jurisdiction', False))
        h.set_checkbox_by_tag(doc, 'NonParticipatingJurisdictionNO', True)

        # Tax jurisdictions
        h.set_plain_text_by_tag(doc, 'CountryTax1', 'SOUTH AFRICA')
        h.set_plain_text_by_tag(doc, 'TIN1', cn(ent.get('tax_number', '')))
        h.set_plain_text_by_tag(doc, 'Tax1Comment', cn(ent.get('tax_1_comment', '')))
        h.set_plain_text_by_tag(doc, 'CountryTax2', cn(ent.get('tax_country_2', '')))
        h.set_plain_text_by_tag(doc, 'TIN2', cn(ent.get('tax_number_2', '')))
        h.set_plain_text_by_tag(doc, 'Tax2Comment', cn(ent.get('tax_2_comment', '')))
        h.set_plain_text_by_tag(doc, 'CountryTax3', cn(ent.get('tax_country_3', '')))
        h.set_plain_text_by_tag(doc, 'TIN3', cn(ent.get('tax_number_3', '')))
        h.set_plain_text_by_tag(doc, 'Tax3Comment', cn(ent.get('tax_3_comment', '')))

        h.set_checkbox_by_tag(doc, 'NoTaxObligations', False)
        h.set_plain_text_by_tag(doc, 'NoTaxObligationComment', '')

        date_str = datetime.now().strftime('%d %B %Y')
        h.set_plain_text_by_tag(doc, 'SignatureName1', cn(kwargs.get('signatory_name', '')))
        h.set_plain_text_by_tag(doc, 'SignatureDate1', date_str)
        h.set_plain_text_by_tag(doc, 'SignatureName2', '')
        h.set_plain_text_by_tag(doc, 'SignatureDate2', '')
        h.set_plain_text_by_tag(doc, 'SignatureName3', '')
        h.set_plain_text_by_tag(doc, 'SignatureDate3', '')

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(EntitySelfCertMandate)