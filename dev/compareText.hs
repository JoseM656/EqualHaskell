-- compareText.hs
import System.Environment (getArgs)

-- Compara línea por línea dos listas de strings
compareLines :: [String] -> [String] -> [(Int, String, String)]
compareLines xs ys = [(i + 1, a, b) | (i, (a, b)) <- zip [0..] (zip xs ys), a /= b]

main :: IO ()
main = do
    args <- getArgs
    case args of
        [file1, file2] -> do
            content1 <- readFile file1
            content2 <- readFile file2

            let lines1 = lines content1
            let lines2 = lines content2
            let differences = compareLines lines1 lines2

            putStrLn $ "Diferencias encontradas: " ++ show (length differences)
            mapM_ (\(n, l1, l2) ->
                putStrLn $ "Línea " ++ show n ++ ":\n  A: " ++ l1 ++ "\n  B: " ++ l2) differences

        _ -> putStrLn "Uso: compareText archivo1 archivo2"
