import io
from datetime import datetime
from docx import Document
from services.mandates.base import MandateGenerator
from services.mandates.factory import MandateFactory


class IndividualSelfCertMandate(MandateGenerator):
    name = 'individual_self_cert'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(io.BytesIO(template_bytes))
        ind = kwargs.get('individual', {})
        h = MandateGenerator

        def cn(v): return v or ''

        h.set_plain_text_by_tag(doc, 'Title', cn(ind.get('title', '')).upper())
        h.set_plain_text_by_tag(doc, 'Initials', cn(ind.get('initials', '')).upper())
        h.set_plain_text_by_tag(doc, 'Firstnames', cn(ind.get('first_name', '')).upper())
        h.set_plain_text_by_tag(doc, 'Surname', cn(ind.get('last_name', '')).upper())
        h.set_plain_text_by_tag(doc, 'IDNumber', cn(ind.get('identification_number', '')))
        h.set_plain_text_by_tag(doc, 'PassportNumber', cn(ind.get('passport_number', '')))
        h.set_plain_text_by_tag(doc, 'PassportExpiry', cn(ind.get('passport_expiry', '')))
        h.set_plain_text_by_tag(doc, 'PassportCountry', cn(ind.get('passport_country', 'South Africa')))
        h.set_plain_text_by_tag(doc, 'DateOfBirth', cn(ind.get('date_of_birth', '')))
        h.set_plain_text_by_tag(doc, 'CountryOfBirth', 'South Africa')
        h.set_plain_text_by_tag(doc, 'BirthTown', cn(ind.get('birth_town', '')))
        h.set_plain_text_by_tag(doc, 'HomeNumberCountry', 'South Africa')
        h.set_plain_text_by_tag(doc, 'HomeNumber', cn(ind.get('home_number', '')))
        h.set_plain_text_by_tag(doc, 'CellNumberCountry', 'South Africa')
        h.set_plain_text_by_tag(doc, 'CellNumber', cn(ind.get('mobile_number', '')))
        h.set_plain_text_by_tag(doc, 'WorkNumberCountry', 'South Africa')
        h.set_plain_text_by_tag(doc, 'WorkNumber', cn(ind.get('work_number', '')))
        h.set_plain_text_by_tag(doc, 'CountryOfTaxNumber', 'South Africa')
        h.set_plain_text_by_tag(doc, 'FaxNumber', cn(ind.get('fax_number', '')))

        h.set_checkbox_by_tag(doc, 'SouthAfricanCitizen', ind.get('za_citizen', True))
        h.set_checkbox_by_tag(doc, 'USCitizen', ind.get('us_citizen', False))

        h.set_plain_text_by_tag(doc, 'CitizenshipCountry1', cn(ind.get('citizenship_country_1', '')))
        h.set_plain_text_by_tag(doc, 'CitizenshipCountry2', cn(ind.get('citizenship_country_2', '')))
        h.set_plain_text_by_tag(doc, 'CitizenshipCountry3', cn(ind.get('citizenship_country_3', '')))
        h.set_plain_text_by_tag(doc, 'PassportNumber1', cn(ind.get('passport_number_1', '')))
        h.set_plain_text_by_tag(doc, 'PassportNumber2', cn(ind.get('passport_number_2', '')))
        h.set_plain_text_by_tag(doc, 'PassportNumber3', cn(ind.get('passport_number_3', '')))
        h.set_plain_text_by_tag(doc, 'PassportCountryOfIssue1', cn(ind.get('passport_country_1', '')))
        h.set_plain_text_by_tag(doc, 'PassportCountryOfIssue2', cn(ind.get('passport_country_2', '')))
        h.set_plain_text_by_tag(doc, 'PassportCountryOfIssue3', cn(ind.get('passport_country_3', '')))

        h.set_plain_text_by_tag(doc, 'TaxIdentificationNumber', cn(ind.get('tax_number', '')))
        h.set_plain_text_by_tag(doc, 'NoTINComment', cn(ind.get('no_tin_comment', '')))

        h.set_plain_text_by_tag(doc, 'TaxCountryForeign1', cn(ind.get('tax_country_1', '')))
        h.set_plain_text_by_tag(doc, 'TaxCountryForeign2', cn(ind.get('tax_country_2', '')))
        h.set_plain_text_by_tag(doc, 'TaxCountryForeign3', cn(ind.get('tax_country_3', '')))
        h.set_plain_text_by_tag(doc, 'TaxNumberForeign1', cn(ind.get('tax_number_1', '')))
        h.set_plain_text_by_tag(doc, 'TaxNumberForeign2', cn(ind.get('tax_number_2', '')))
        h.set_plain_text_by_tag(doc, 'TaxNumberForeign3', cn(ind.get('tax_number_3', '')))
        h.set_plain_text_by_tag(doc, 'TaxNAComment1', cn(ind.get('tax_na_comment_1', '')))
        h.set_plain_text_by_tag(doc, 'TaxNAComment2', cn(ind.get('tax_na_comment_2', '')))
        h.set_plain_text_by_tag(doc, 'TaxNAComment3', cn(ind.get('tax_na_comment_3', '')))

        h.set_plain_text_by_tag(doc, 'NoneTaxCountryComment', cn(ind.get('no_tax_country_comment', '')))
        h.set_plain_text_by_tag(doc, 'SignedAt', cn(ind.get('signed_at', '')))
        h.set_plain_text_by_tag(doc, 'SignedOnDate', datetime.now().strftime('%d %B %Y'))
        h.set_plain_text_by_tag(doc, 'FullNameAssisted', cn(ind.get('assistant_name', '')))
        h.set_plain_text_by_tag(doc, 'AssistantCapacity', cn(ind.get('assistant_capacity', '')))

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(IndividualSelfCertMandate)