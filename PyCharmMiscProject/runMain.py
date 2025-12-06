import calculate1
import GetStockPrice
import StockWkly5PUp
import GetExcelColToTxt

def addIt(a,b):
    print("running add")
    print(calculate1.add(a,b))
    GetStockPrice.get_nse_stock_price("LTIM.NS")
    GetExcelColToTxt.extract_column_to_txt("all-listed-companies.xlsx",
                   "all-listed-companies",
                   "NSE Code",
                   "nse_company_list.txt")
    StockWkly5PUp.screen_nse_stocks()




if __name__ == '__main__':
    addIt(1,2)
