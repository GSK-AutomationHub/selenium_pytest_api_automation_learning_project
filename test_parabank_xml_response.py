import requests
import xml.etree.ElementTree as et

def test_parabank_account_xml_response():
    response = requests.get('https://parabank.parasoft.com/parabank/services/bank/accounts/13344')
    root = et.fromstring(response.content)
    et.indent(root)  # for pretty printing
    xml_string = et.tostring(root, encoding='unicode')
    print(xml_string)
    xml = et.ElementTree(root)
    assert xml.getroot().tag == 'account'
    assert xml.find('customerId').text == '12212'
    assert xml.find('balance').text == '5022.93'


def test_parabank_customer_xml_response():
    response = requests.get('https://parabank.parasoft.com/parabank/services/bank/customers/12212')
    root = et.fromstring(response.content)
    et.indent(root)  # for pretty printing
    xml_string = et.tostring(root, encoding='unicode')
    xml = et.ElementTree(root)
    print(xml_string)
    assert response.status_code == 200
    assert response.headers['content-type'] == 'application/xml'
    assert xml.getroot().tag == 'customer'
    assert xml.find('phoneNumber').text == '310-447-4121'
    assert len(xml.findall('.//address/*')) == 4
    print([item.text for item in xml.findall('.//address/*')])